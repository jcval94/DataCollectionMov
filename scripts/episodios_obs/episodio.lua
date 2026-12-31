obs = obslua
local ultimo = ""
local function sincronizar()
    if obs.obs_frontend_recording_active() or obs.obs_frontend_replay_buffer_active() then return end
    local f = io.open(os.getenv("LOCALAPPDATA") .. "/EpisodiosOBS/actual.txt", "r")
    if not f then return end
    local fecha, ruta = tonumber(f:read("*l")), f:read("*l")
    f:close()
    if not fecha or not ruta or os.time() - fecha > 10 then return end
    local cfg = obs.obs_frontend_get_profile_config()
    if not cfg then return end
    local cambio = false
    for _, clave in ipairs({{"SimpleOutput","FilePath"},{"AdvOut","RecFilePath"},{"AdvOut","FFFilePath"}}) do
        if obs.config_get_string(cfg, clave[1], clave[2]) ~= ruta then
            obs.config_set_string(cfg, clave[1], clave[2], ruta)
            cambio = true
        end
    end
    if cambio then obs.config_save_safe(cfg, "tmp", "bak") end
    if ultimo ~= ruta then obs.script_log(obs.LOG_INFO, "Carpeta de grabacion: " .. ruta); ultimo = ruta end
end
function script_load(settings) obs.timer_add(sincronizar, 1000) end
function script_unload() obs.timer_remove(sincronizar) end

