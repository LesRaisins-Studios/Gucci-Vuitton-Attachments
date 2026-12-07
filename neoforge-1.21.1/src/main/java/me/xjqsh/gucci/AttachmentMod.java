package me.xjqsh.gucci;

import com.tacz.guns.api.resource.ResourceManager;
import net.neoforged.fml.common.Mod;

@Mod("guccivuitton")
public class AttachmentMod {
    public AttachmentMod() {
        ResourceManager.registerExportResource(AttachmentMod.class, "/assets/guccivuitton/custom/gucci_vuitton_attachment");
    }
}
