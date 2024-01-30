local function getTiles()
    Tiles = emu:readRange(39168, 768)
end

local function getEnemies()
    Enemies = 0
end

local function getOffset()
    Offset = (emu:read16(51812) // 8) % 16
end

local function writeFile()
    local file = io.open("/Users/owen/NEA/WarI-O/data.scrow", "w")
    file:write(Tiles, "\n!N!N!N!N\n", Offset, "\n!N!N!N!N\n", Enemies)
    file:close()
end

local function getAllData()
    getTiles()
    getEnemies()
    getOffset()
    writeFile()
end

callbacks:add("frame", getAllData)
