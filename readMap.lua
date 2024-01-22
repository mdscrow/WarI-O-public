function f()
    file = io.open("/Users/owen/NEA/WarI-O/mapdata.scrow", "w")
    file:write(emu:readRange(39168, 768))
    file:close()
end

callbacks:add("frame", f)
