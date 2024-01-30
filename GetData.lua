local function getTiles()
    return emu:readRange(39168, 768)
end

local function getEnemies()
    return 0
end

local function getOffset()
    return (emu:read16(51811) // 256) % 16
end

local function writeFile()
    local datafile = io.open("/Users/owen/NEA/WarI-O/data.scrow", "w")
    datafile:write(getTiles(), "\n!N!N!N!N\n", getOffset(), "\n!N!N!N!N\n", getEnemies())
    datafile:close()
end

local function getAllData()
    getTiles()
    getEnemies()
    getOffset()
    writeFile()
end

callbacks:add("frame", getAllData)
