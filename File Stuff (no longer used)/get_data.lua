local function getTiles()
    return emu:readRange(39168, 768)
end

local function getClosestEnemy()
    return emu:readRange(53248, 256)
end

local function getWarioPos()
    return emu:readRange(51809, 4)
end



local function writeFile()
    local datafile = io.open("/Users/owen/NEA/WarI-O/data.scrow", "w")
    datafile:write("768,256,4\n", getTiles(), getClosestEnemy(), getWarioPos())
    datafile:close()
end


callbacks:add("frame", writeFile)
