function f()
    file = io.open("C:/Users/ohamm/Desktop/NEA/mapdata.scrow","w")
    file:write(emu:readRange(39168,768))
    file:close()
end

callbacks:add("frame", f)
