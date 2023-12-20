function HandleBotKeys()
    F = io.open("C:/Users/ohamm/Desktop/NEA/inputs", 'r')
    Increment = 0
    for i in F:lines() do
        if i == '1' then
            emu:addKey(Increment)
        else
            emu:clearKey(Increment)
        end
        Increment = Increment + 1
        if Increment == 2 then
            Increment = Increment + 2
        end
    end
    F:close()
end

callbacks:add("frame", HandleBotKeys)

--for use in mGBA. The warnings are just references to the mGBA API the program is fully functional
