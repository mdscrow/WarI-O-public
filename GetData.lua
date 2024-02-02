local function getTiles()
    return emu:readRange(39168, 768)
end

local function getWarioX()
    return emu:read16(51812)
end

local function getWarioY()
    return emu:read16(51810)
end

local function getClosestEnemy()
    return emu:readRange(53504, 16)
end

local function getOffset()
    return (emu:read16(51811) // 256) % 16
end

local function writeFile()
    local datafile = io.open("/Users/owen/NEA/WarI-O/data.scrow", "w")
    datafile:write(getTiles(), "\n!N!N!N!N\n", getOffset(), "\n!N!N!N!N\n", getClosestEnemy(), "\n!N!N!N!N\n",
        getWarioX(), getWarioY())
    datafile:close()
end


callbacks:add("frame", writeFile)
