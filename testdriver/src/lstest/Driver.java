package lstest;

import com.mojang.blaze3d.platform.Window;
import dev.ftb.mods.ftbquests.client.ClientQuestFile;
import java.io.IOException;
import java.lang.reflect.Field;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.util.ArrayDeque;
import java.util.Deque;
import net.minecraft.client.Minecraft;
import net.minecraft.client.Screenshot;
import net.minecraft.client.gui.components.AbstractWidget;
import net.minecraft.client.gui.components.events.GuiEventListener;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.world.Difficulty;
import net.minecraft.world.level.GameRules;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.LevelSettings;
import net.minecraft.world.level.WorldDataConfiguration;
import net.minecraft.world.level.levelgen.WorldOptions;
import net.minecraft.world.level.levelgen.presets.WorldPresets;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.fml.common.Mod;
import net.neoforged.fml.loading.FMLPaths;
import net.neoforged.neoforge.client.event.ClientTickEvent;
import net.neoforged.neoforge.common.NeoForge;
import org.lwjgl.glfw.GLFW;

/**
 * Local test helper, never shipped: runs the commands dropped in testdriver/cmd.txt inside the game, so
 * screens can be exercised and captured without touching the desktop.
 */
@Mod(value = "lstestdriver", dist = Dist.CLIENT)
public final class Driver {
    private boolean watching;
    private final Path dir = FMLPaths.GAMEDIR.get().resolve("testdriver");
    private final Deque<String> queue = new ArrayDeque<>();
    private int sleep;
    private int holdTicks;
    private final java.util.List<net.minecraft.client.KeyMapping> held = new java.util.ArrayList<>();
    private int waited;
    private net.minecraft.core.BlockPos digPos;
    private int digTicks;
    private java.util.function.BooleanSupplier speedCheck;
    private int poll;

    public Driver() {
        NeoForge.EVENT_BUS.addListener(ClientTickEvent.Post.class, event -> tick());
    }

    private void log(String line) {
        try {
            Files.createDirectories(dir);
            Files.writeString(dir.resolve("out.log"), line + "\n", StandardCharsets.UTF_8,
                    StandardOpenOption.CREATE, StandardOpenOption.APPEND);
        } catch (IOException e) {
            throw new IllegalStateException(e);
        }
    }

    private void tick() {
        if (++poll % 10 == 0) {
            Path in = dir.resolve("cmd.txt");
            if (Files.exists(in)) {
                try {
                    for (String line : Files.readAllLines(in)) {
                        if (!line.isBlank()) queue.add(line.trim());
                    }
                    Files.delete(in);
                } catch (IOException e) {
                    log("read error " + e);
                }
            }
        }
        if (holdTicks > 0 && --holdTicks == 0) {
            for (net.minecraft.client.KeyMapping k : held) k.setDown(false);
            held.clear();
        }
        if (speedCheck != null && speedCheck.getAsBoolean()) speedCheck = null;
        if (digPos != null) {
            Minecraft mc = Minecraft.getInstance();
            if (mc.level == null || mc.player == null || --digTicks <= 0 || mc.level.getBlockState(digPos).isAir()) {
                log("dig finished air=" + (mc.level != null && mc.level.getBlockState(digPos).isAir()) + " ticksLeft=" + digTicks);
                digPos = null;
            } else {
                mc.gameMode.continueDestroyBlock(digPos, net.minecraft.core.Direction.NORTH);
            }
        }
        if (sleep > 0) {
            sleep--;
            return;
        }
        while (!queue.isEmpty() && sleep == 0) {
            String line = queue.poll();
            try {
                run(line);
            } catch (Throwable e) {
                log("ERROR " + line + " -> " + e);
                for (StackTraceElement el : e.getStackTrace()) log("    " + el);
            }
        }
    }

    private void run(String line) throws Exception {
        Minecraft mc = Minecraft.getInstance();
        String[] a = line.split(" ");
        Screen screen = mc.screen;
        Window window = mc.getWindow();
        switch (a[0]) {
            case "wait" -> sleep = Integer.parseInt(a[1]);
            case "waitscreen", "waitworld" -> {
                boolean world = a[0].equals("waitworld");
                boolean ok = world ? mc.level != null && mc.player != null && mc.screen == null && mc.getOverlay() == null
                        : screen != null && screen.getClass().getSimpleName().equals(a[1]) && mc.getOverlay() == null;
                int limit = Integer.parseInt(a[a.length - 1]);
                if (ok) {
                    log("reached " + line + " after " + waited + " ticks");
                    waited = 0;
                } else if (++waited > limit) {
                    log("TIMEOUT " + line + ", screen is " + (screen == null ? "none" : screen.getClass().getName()));
                    waited = 0;
                    queue.clear();
                } else {
                    queue.addFirst(line);
                    sleep = 1;
                }
            }
            case "state" -> log("state screen=" + (screen == null ? "none" : screen.getClass().getName())
                    + " window=" + window.getScreenWidth() + "x" + window.getScreenHeight()
                    + " gui=" + window.getGuiScaledWidth() + "x" + window.getGuiScaledHeight()
                    + " scale=" + window.getGuiScale() + " fps=" + mc.getFps() + " world=" + (mc.level != null));
            case "widgets" -> {
                for (GuiEventListener child : screen.children()) {
                    if (child instanceof AbstractWidget w) {
                        log("widget " + w.getClass().getSimpleName() + " " + w.getX() + "," + w.getY() + " "
                                + w.getWidth() + "x" + w.getHeight() + " " + w.getMessage().getString());
                    }
                }
            }
            case "shot" -> {
                Screenshot.grab(mc.gameDirectory, a[1] + ".png", mc.getMainRenderTarget(), message -> {});
                log("shot " + a[1]);
            }
            case "click" -> {
                double x = Double.parseDouble(a[1]), y = Double.parseDouble(a[2]);
                move(mc, x, y);
                int button = a.length > 3 ? Integer.parseInt(a[3]) : 0;
                boolean used = screen.mouseClicked(x, y, button);
                if (mc.screen != null) mc.screen.mouseReleased(x, y, button);
                log("click " + x + "," + y + " handled=" + used);
            }
            case "move" -> move(mc, Double.parseDouble(a[1]), Double.parseDouble(a[2]));
            case "scroll" -> {
                double x = Double.parseDouble(a[1]), y = Double.parseDouble(a[2]);
                move(mc, x, y);
                screen.mouseScrolled(x, y, 0, Double.parseDouble(a[3]));
            }
            case "key" -> screen.keyPressed(Integer.parseInt(a[1]), 0, 0);
            case "type" -> {  // type <text>: types the rest of the line as the keyboard would (NeoForge screen events fire, so overlays such as EMI get it)
                var m = mc.keyboardHandler.getClass().getDeclaredMethod("charTyped", long.class, int.class, int.class);
                m.setAccessible(true);
                for (char c : line.substring(5).toCharArray()) m.invoke(mc.keyboardHandler, mc.getWindow().getWindow(), (int) c, 0);
            }
            case "recipes" -> {  // recipes <item id>: every recipe with an ingredient that takes the item, as JSON
                var item = net.minecraft.core.registries.BuiltInRegistries.ITEM.get(net.minecraft.resources.ResourceLocation.parse(a[1]));
                var stack = new net.minecraft.world.item.ItemStack(item);
                var ops = mc.level.registryAccess().createSerializationContext(com.mojang.serialization.JsonOps.INSTANCE);
                int n = 0;
                for (var holder : mc.level.getRecipeManager().getRecipes()) {
                    boolean usa = false;
                    for (var ing : holder.value().getIngredients()) usa |= !ing.isEmpty() && ing.test(stack);
                    if (!usa) continue;
                    n++;
                    String json = net.minecraft.world.item.crafting.Recipe.CODEC.encodeStart(ops, holder.value())
                            .result().map(Object::toString).orElse("(not encodable) " + holder.value().getResultItem(mc.level.registryAccess()));
                    log("recipe " + a[1] + " " + holder.id() + " " + json);
                }
                log("recipes " + a[1] + " " + n);
            }
            case "recipe" -> {  // recipe <recipe id>...: each recipe as the game loaded it, as JSON, or MISSING
                var ops = mc.level.registryAccess().createSerializationContext(com.mojang.serialization.JsonOps.INSTANCE);
                for (int i = 1; i < a.length; i++) {
                    var holder = mc.level.getRecipeManager().byKey(net.minecraft.resources.ResourceLocation.parse(a[i]));
                    log("recipe " + a[i] + " " + (holder.isEmpty() ? "MISSING"
                            : net.minecraft.world.item.crafting.Recipe.CODEC.encodeStart(ops, holder.get().value()).result().map(Object::toString).orElse("unencodable")));
                }
            }
            case "emihas" -> {  // emihas <item id>...: whether each item is in EMI's index (hidden items are not)
                java.util.Set<String> ids = new java.util.HashSet<>();
                for (Object st : (java.util.Collection<?>) Class.forName("dev.emi.emi.registry.EmiStackList").getField("filteredStacks").get(null))
                    ids.add(String.valueOf(st.getClass().getMethod("getId").invoke(st)));
                for (int i = 1; i < a.length; i++) log("emihas " + a[i] + " " + (ids.contains(a[i]) ? "shown" : "hidden"));
            }
            case "realclick" -> {  // realclick x y [button]: a click through the mouse handler, as a real one (overlays such as EMI see it)
                move(mc, Double.parseDouble(a[1]), Double.parseDouble(a[2]));
                int button = a.length > 3 ? Integer.parseInt(a[3]) : 0;
                var m = mc.mouseHandler.getClass().getDeclaredMethod("onPress", long.class, int.class, int.class, int.class);
                m.setAccessible(true);
                m.invoke(mc.mouseHandler, mc.getWindow().getWindow(), button, GLFW.GLFW_PRESS, 0);
                m.invoke(mc.mouseHandler, mc.getWindow().getWindow(), button, GLFW.GLFW_RELEASE, 0);
                log("realclick " + a[1] + "," + a[2]);
            }
            case "gamekey" -> {  // gamekey <glfw>: press and release a key as the game sees it, no screen needed
                long w = mc.getWindow().getWindow();
                int k = Integer.parseInt(a[1]);
                mc.keyboardHandler.keyPress(w, k, 0, 1, 0);
                mc.keyboardHandler.keyPress(w, k, 0, 0, 0);
            }
            case "close" -> {
                if (screen != null) screen.onClose();
            }
            case "presskey" -> {  // presskey <glfw code>: a key press in the world, as key bindings see it
                net.minecraft.client.KeyMapping.click(com.mojang.blaze3d.platform.InputConstants.Type.KEYSYM.getOrCreate(Integer.parseInt(a[1])));
                log("presskey " + a[1]);
            }
            case "akashic" -> {  // akashic <mod>: what the tome's book screen asks the server for, on the held tome
                var sp = mc.getSingleplayerServer().getPlayerList().getPlayer(mc.player.getUUID());
                try {
                    var m = Class.forName("vazkii.akashictome.MorphingHandler").getMethod("getShiftStackForMod", net.minecraft.world.item.ItemStack.class, String.class);
                    var novo = (net.minecraft.world.item.ItemStack) m.invoke(null, sp.getMainHandItem(), a[1]);
                    log("akashic " + a[1] + " -> " + novo.getItem());
                    sp.setItemInHand(net.minecraft.world.InteractionHand.MAIN_HAND, novo);
                } catch (Exception ex) { log("akashic error " + ex); }
            }
            case "inv" -> mc.setScreen(new net.minecraft.client.gui.screens.inventory.InventoryScreen(mc.player));
            case "emi" -> {  // emi <recipe id>: open that recipe in EMI's recipe screen (EMI must have finished loading)
                var r = dev.emi.emi.api.EmiApi.getRecipeManager().getRecipe(net.minecraft.resources.ResourceLocation.parse(a[1]));
                if (r == null) log("emi: no recipe " + a[1]); else { dev.emi.emi.api.EmiApi.displayRecipe(r); log("emi " + a[1]); }
            }
            case "load" -> {  // load <save folder>: open an existing world from saves/
                mc.createWorldOpenFlows().openWorld(a[1], () -> log("load failed " + a[1]));
                log("loading world " + a[1]);
            }
            case "world" -> {
                LevelSettings settings = new LevelSettings(a[1], GameType.CREATIVE, false, Difficulty.NORMAL, true,
                        new GameRules(), WorldDataConfiguration.DEFAULT);
                // world <name> [seed]: a fixed seed gives comparable runs
                WorldOptions options = a.length > 2 ? new WorldOptions(Long.parseLong(a[2]), true, false)
                        : WorldOptions.defaultWithRandomSeed();
                mc.createWorldOpenFlows().createFreshLevel(a[1], settings, options,
                        WorldPresets::createNormalWorldDimensions, screen);
                log("creating world " + a[1]);
            }
            case "cmd" -> mc.player.connection.sendCommand(line.substring(4));
            case "hold" -> {  // hold <forward|back|left|right|jump|sneak|attack|sprint>[,...] <ticks>
                var o = mc.options;
                for (String k : a[1].split(",")) {
                    var km = switch (k) {
                        case "forward" -> o.keyUp; case "back" -> o.keyDown; case "left" -> o.keyLeft; case "right" -> o.keyRight;
                        case "jump" -> o.keyJump; case "sneak" -> o.keyShift; case "attack" -> o.keyAttack; default -> o.keySprint;
                    };
                    km.setDown(true);
                    held.add(km);
                }
                holdTicks = Integer.parseInt(a[2]);
            }
            case "fly" -> {
                mc.player.getAbilities().flying = true;
                mc.player.onUpdateAbilities();
            }
            case "speed" -> {  // speed <label> <ticks>: average horizontal speed from now on, in blocks a second
                var from = mc.player.position();
                int ticks = Integer.parseInt(a[2]);
                long start = mc.level.getGameTime();
                speedCheck = () -> {
                    if (mc.player == null || mc.level.getGameTime() - start < ticks) return false;
                    double d = mc.player.position().subtract(from).horizontalDistance() / (mc.level.getGameTime() - start) * 20;
                    log(String.format(java.util.Locale.ROOT, "speed %s %.1f y=%.0f gliding=%s", a[1], d, mc.player.getY(), mc.player.isFallFlying()));
                    return true;
                };
            }
            case "ringfly" -> {  // ringfly: wears, lights and flies with a Green Ring. ringgear <n>: that gear (integrated server only)
                var server = mc.getSingleplayerServer();
                var id = mc.player.getUUID();
                server.execute(() -> {
                    var sp = server.getPlayerList().getPlayer(id);
                    var ring = new net.minecraft.world.item.ItemStack(net.minecraft.core.registries.BuiltInRegistries.ITEM.get(
                            net.minecraft.resources.ResourceLocation.parse("createlanterns:power_ring")));
                    var result = io.github.vidarrcrib.createlanterns.ring.RingService.bestow(sp, ring);
                    var state = io.github.vidarrcrib.createlanterns.ring.RingService.worn(sp);
                    if (state == null) { log("ringfly not worn: " + result); return; }
                    state.setEnergy(1000000);
                    boolean lit = io.github.vidarrcrib.createlanterns.ring.RingService.light(sp, state, true);
                    log("ringfly " + result + " lit=" + lit);
                });
            }
            case "ringtoggle" -> {
                var server = mc.getSingleplayerServer();
                var id = mc.player.getUUID();
                server.execute(() -> {
                    var sp = server.getPlayerList().getPlayer(id);
                    io.github.vidarrcrib.createlanterns.ring.RingFlight.toggle(sp);
                    log("ringtoggle flying=" + io.github.vidarrcrib.createlanterns.ring.RingFlight.carries(sp)
                            + " gears=" + java.util.Arrays.toString(io.github.vidarrcrib.createlanterns.ring.FlightLimits.gears()));
                });
            }
            case "ringgear" -> log("ringgear " + io.github.vidarrcrib.createlanterns.client.flight.FlightControls.shift(mc.player, Integer.parseInt(a[1])));
            case "pos" -> {
                var p = mc.player;
                log("pos " + (a.length > 1 ? a[1] + " " : "") + p.level().dimension().location() + String.format(" %.2f %.2f %.2f", p.getX(), p.getY(), p.getZ())
                        + String.format(" vel %.3f %.3f %.3f", p.getDeltaMovement().x, p.getDeltaMovement().y, p.getDeltaMovement().z)
                        + " ground=" + p.onGround() + " flying=" + p.getAbilities().flying + " mayfly=" + p.getAbilities().mayfly
                        + " nogravity=" + p.isNoGravity() + " pose=" + p.getPose() + " vehicle=" + p.getVehicle()
                        + " input=" + p.input.forwardImpulse + "/" + p.input.leftImpulse + " speed=" + p.getSpeed());
            }
            case "useon" -> {  // useon x y z face: right-click that block face with the held item
                var pos = new net.minecraft.core.BlockPos(Integer.parseInt(a[1]), Integer.parseInt(a[2]), Integer.parseInt(a[3]));
                var face = net.minecraft.core.Direction.byName(a[4]);
                var hit = new net.minecraft.world.phys.BlockHitResult(net.minecraft.world.phys.Vec3.atCenterOf(pos).relative(face, 0.5), face, pos, false);
                log("useon " + mc.gameMode.useItemOn(mc.player, net.minecraft.world.InteractionHand.MAIN_HAND, hit));
            }
            case "tinkers" -> {  // tinkers <tool id> <block id>: gives a random-material Tinkers tool that can harvest that block (integrated server only)
                var server = mc.getSingleplayerServer();
                var uuid = mc.player.getUUID();
                server.execute(() -> {
                    try {
                        var sp = server.getPlayerList().getPlayer(uuid);
                        var item = net.minecraft.core.registries.BuiltInRegistries.ITEM.get(net.minecraft.resources.ResourceLocation.parse(a[1]));
                        var target = net.minecraft.core.registries.BuiltInRegistries.BLOCK.get(net.minecraft.resources.ResourceLocation.parse(a[2])).defaultBlockState();
                        var iface = Class.forName("modernmods.modernfoundry.library.tools.item.IModifiable");
                        var build = Class.forName("modernmods.modernfoundry.library.tools.helper.ToolBuildHandler").getMethod("buildItemRandomMaterials", iface, net.minecraft.util.RandomSource.class);
                        net.minecraft.world.item.ItemStack st = net.minecraft.world.item.ItemStack.EMPTY;
                        for (int i = 0; i < 400 && (st.isEmpty() || !st.isCorrectToolForDrops(target)); i++)
                            st = (net.minecraft.world.item.ItemStack) build.invoke(null, item, sp.getRandom());
                        sp.getInventory().setItem(sp.getInventory().selected, st);
                        log("tinkers " + st + " correct=" + st.isCorrectToolForDrops(target));
                    } catch (Throwable t) { log("ERROR tinkers " + t); }
                });
            }
            case "packed" -> {  // packed x y z: marks a Sophisticated storage as packed, like its packing tape
                var server = mc.getSingleplayerServer();
                var pos = new net.minecraft.core.BlockPos(Integer.parseInt(a[1]), Integer.parseInt(a[2]), Integer.parseInt(a[3]));
                var dim = mc.level.dimension();
                server.execute(() -> {
                    try {
                        var be = server.getLevel(dim).getBlockEntity(pos);
                        be.getClass().getMethod("setPacked", boolean.class).invoke(be, true);
                        log("packed " + be.getClass().getSimpleName() + " isPacked=" + be.getClass().getMethod("isPacked").invoke(be));
                    } catch (Throwable t) { log("ERROR packed " + t); }
                });
            }
            case "drops" -> {  // drops x y z: lists (server side) the item entities within 4 blocks and the player's inventory
                var server = mc.getSingleplayerServer();
                var pos = new net.minecraft.core.BlockPos(Integer.parseInt(a[1]), Integer.parseInt(a[2]), Integer.parseInt(a[3]));
                var dim = mc.level.dimension();
                var uuid = mc.player.getUUID();
                server.execute(() -> {
                    StringBuilder b = new StringBuilder("drops ground=[");
                    for (var e : server.getLevel(dim).getEntitiesOfClass(net.minecraft.world.entity.item.ItemEntity.class, new net.minecraft.world.phys.AABB(pos).inflate(4)))
                        b.append(e.getItem()).append(" ").append(e.getItem().getComponentsPatch()).append("; ");
                    b.append("] inventory=[");
                    var inv = server.getPlayerList().getPlayer(uuid).getInventory();
                    for (int i = 0; i < inv.getContainerSize(); i++)
                        if (!inv.getItem(i).isEmpty() && i != inv.selected) b.append(inv.getItem(i)).append(" ").append(inv.getItem(i).getComponentsPatch()).append("; ");
                    log(b.append("]").toString());
                });
            }
            case "srvbreak" -> {  // srvbreak x y z: the real server player breaks that block through ServerPlayerGameMode.destroyBlock
                var server = mc.getSingleplayerServer();
                var pos = new net.minecraft.core.BlockPos(Integer.parseInt(a[1]), Integer.parseInt(a[2]), Integer.parseInt(a[3]));
                var uuid = mc.player.getUUID();
                server.execute(() -> log("srvbreak " + server.getPlayerList().getPlayer(uuid).gameMode.destroyBlock(pos)));
            }
            case "watch" -> {  // watch: logs (server side) block drops events and item entities joining/leaving the level
                if (!watching) {
                    watching = true;
                    NeoForge.EVENT_BUS.addListener((net.neoforged.neoforge.event.level.BlockDropsEvent e) ->
                        log("watch BlockDropsEvent " + e.getState() + " at " + e.getPos() + " tool=" + e.getTool() + " breaker=" + e.getBreaker() + " drops=" + e.getDrops().stream().map(x -> x.getItem().toString()).toList() + " canceled=" + e.isCanceled()));
                    NeoForge.EVENT_BUS.addListener(net.neoforged.bus.api.EventPriority.LOWEST, true, (net.neoforged.neoforge.event.entity.EntityJoinLevelEvent e) -> {
                        if (!e.getLevel().isClientSide && e.getEntity() instanceof net.minecraft.world.entity.item.ItemEntity it)
                            log("watch join " + it.getItem() + " at " + it.blockPosition() + " canceled=" + e.isCanceled());
                    });
                    NeoForge.EVENT_BUS.addListener((net.neoforged.neoforge.event.entity.EntityLeaveLevelEvent e) -> {
                        if (!e.getLevel().isClientSide && e.getEntity() instanceof net.minecraft.world.entity.item.ItemEntity it)
                            log("watch leave " + it.getItem() + " removal=" + it.getRemovalReason());
                    });
                    NeoForge.EVENT_BUS.addListener((net.neoforged.neoforge.event.level.BlockEvent.BreakEvent e) -> {
                        var pl = e.getPlayer();
                        StringBuilder st = new StringBuilder();
                        for (var f : Thread.currentThread().getStackTrace()) {
                            String c = f.getClassName();
                            if (c.startsWith("net.minecraft.server") || c.startsWith("modernmods") || c.contains("ServerGamePacket") || c.startsWith("net.neoforged.neoforge.common"))
                                st.append(c.substring(c.lastIndexOf('.') + 1)).append('.').append(f.getMethodName()).append(':').append(f.getLineNumber()).append(" < ");
                        }
                        log("watch BreakEvent " + e.getState() + " at " + e.getPos() + " hand=" + pl.getMainHandItem() + " slot=" + pl.getInventory().selected
                            + " hasCorrect=" + pl.hasCorrectToolForDrops(e.getState()) + " itemCorrect=" + pl.getMainHandItem().isCorrectToolForDrops(e.getState())
                            + " canHarvest=" + e.getState().canHarvestBlock(e.getLevel(), e.getPos(), pl) + " trace=" + st);
                    });
                    NeoForge.EVENT_BUS.addListener((net.neoforged.neoforge.event.entity.player.PlayerEvent.HarvestCheck e) ->
                        log("watch HarvestCheck " + e.getTargetBlock() + " hand=" + e.getEntity().getMainHandItem() + " canHarvest=" + e.canHarvest()));
                }
                log("watch on");
            }
            case "dig" -> {  // dig x y z [ticks]: break that block with the held tool, through the client game mode
                digPos = new net.minecraft.core.BlockPos(Integer.parseInt(a[1]), Integer.parseInt(a[2]), Integer.parseInt(a[3]));
                digTicks = a.length > 4 ? Integer.parseInt(a[4]) : 400;
                log("dig start " + mc.gameMode.startDestroyBlock(digPos, net.minecraft.core.Direction.NORTH));
            }
            case "carrykey" -> {  // carrykey true|false: holds Carry On's key down (reflection, the mod is not a build dependency)
                var key = (net.minecraft.client.KeyMapping) Class.forName("tschipp.carryon.client.keybinds.CarryOnKeybinds").getField("carryKey").get(null);
                key.setDown(Boolean.parseBoolean(a[1]));
                log("carrykey " + a[1] + " isDown=" + key.isDown());
            }
            case "use" -> mc.gameMode.useItem(mc.player, net.minecraft.world.InteractionHand.MAIN_HAND);
            case "slot" -> mc.player.getInventory().selected = Integer.parseInt(a[1]);
            case "quests" -> ClientQuestFile.openGui();
            case "chapter" -> ClientQuestFile.INSTANCE.getQuestScreen().orElseThrow()
                    .selectChapter(ClientQuestFile.INSTANCE.getChapter(Long.parseUnsignedLong(a[1], 16)));
            case "quest" -> ClientQuestFile.INSTANCE.getQuestScreen().orElseThrow()
                    .viewQuest(ClientQuestFile.INSTANCE.getQuest(Long.parseUnsignedLong(a[1], 16)));
            case "closequest" -> ClientQuestFile.INSTANCE.getQuestScreen().orElseThrow().closeQuest();
            case "zoom" -> ClientQuestFile.INSTANCE.getQuestScreen().orElseThrow().addZoom(Double.parseDouble(a[1]));
            case "guiscale" -> {
                mc.options.guiScale().set(Integer.parseInt(a[1]));
                mc.resizeDisplay();
            }
            case "size" -> GLFW.glfwSetWindowSize(window.getWindow(), Integer.parseInt(a[1]), Integer.parseInt(a[2]));
            case "mem" -> memory(a.length > 1 ? a[1] : "");
            case "gc" -> System.gc();
            case "quit" -> {
                log("quit");
                mc.stop();
            }
            default -> log("unknown command " + line);
        }
    }

    private static void move(Minecraft mc, double x, double y) throws ReflectiveOperationException {
        Window window = mc.getWindow();
        set(mc, "xpos", x * window.getScreenWidth() / window.getGuiScaledWidth());
        set(mc, "ypos", y * window.getScreenHeight() / window.getGuiScaledHeight());
    }

    private static void set(Minecraft mc, String name, double value) throws ReflectiveOperationException {
        Field field = mc.mouseHandler.getClass().getDeclaredField(name);
        field.setAccessible(true);
        field.setDouble(mc.mouseHandler, value);
    }

    private void memory(String label) throws IOException {
        Runtime rt = Runtime.getRuntime();
        StringBuilder out = new StringBuilder("mem " + label + " heapUsed=" + (rt.totalMemory() - rt.freeMemory()) / 1048576
                + "MB heapCommitted=" + rt.totalMemory() / 1048576 + "MB heapMax=" + rt.maxMemory() / 1048576 + "MB");
        Path status = Path.of("/proc/self/status");
        if (Files.exists(status)) {
            for (String line : Files.readAllLines(status)) {
                if (line.startsWith("VmRSS") || line.startsWith("VmHWM") || line.startsWith("VmSwap")) {
                    out.append(' ').append(line.replaceAll("\\s+", ""));
                }
            }
        }
        log(out.toString());
    }
}
