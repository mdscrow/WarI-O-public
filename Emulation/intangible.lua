function god()
    emu:write8(51850,01)
end

callbacks:add("frame", god)