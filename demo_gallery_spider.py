# coding=utf-8
"""TVBox Lite 自带的演示源：用来验证「本地 .py 导入」和「书页翻页图集」。

导入方式：设置 → 导入 .py → 选本文件。
图集使用 picsum.photos 的随机图片，需要联网。
"""

import json

IMAGES = [
    "https://picsum.photos/seed/tvboxlite1/900/1350",
    "https://picsum.photos/seed/tvboxlite2/900/1350",
    "https://picsum.photos/seed/tvboxlite3/900/1350",
    "https://picsum.photos/seed/tvboxlite4/900/1350",
    "https://picsum.photos/seed/tvboxlite5/900/1350",
    "https://picsum.photos/seed/tvboxlite6/900/1350",
    "https://picsum.photos/seed/tvboxlite7/900/1350",
    "https://picsum.photos/seed/tvboxlite8/900/1350",
    "https://picsum.photos/seed/tvboxlite9/900/1350",
    "https://picsum.photos/seed/tvboxlite10/900/1350",
]

VIDEO = "https://www.w3schools.com/html/mov_bbb.mp4"


class Spider(object):

    def init(self, extend=""):
        pass

    def getName(self):
        return "演示源"

    def getDependence(self):
        return []

    def homeContent(self, filter):
        return json.dumps({
            "class": [
                {"type_id": "gallery", "type_name": "书页图集"},
                {"type_id": "video", "type_name": "视频"},
            ],
            "list": [
                {"vod_id": "g1", "vod_name": "演示图集 · 十页", "vod_pic": IMAGES[0],
                 "vod_remarks": "图集翻页"},
                {"vod_id": "v1", "vod_name": "演示视频", "vod_pic": "",
                 "vod_remarks": "直链"},
            ],
        }, ensure_ascii=False)

    def categoryContent(self, tid, pg, filter, extend):
        items = [
            {"vod_id": "g1", "vod_name": "演示图集 · 十页", "vod_pic": IMAGES[0],
             "vod_remarks": "图集翻页"},
            {"vod_id": "v1", "vod_name": "演示视频", "vod_pic": "",
             "vod_remarks": "直链"},
        ]
        return json.dumps({"page": 1, "pagecount": 1, "limit": 24, "total": len(items),
                           "list": items}, ensure_ascii=False)

    def detailContent(self, ids):
        vid = str(ids[0]) if isinstance(ids, (list, tuple)) and ids else str(ids)
        if vid.startswith("g"):
            vod = {
                "vod_id": "g1",
                "vod_name": "演示图集 · 十页",
                "vod_pic": IMAGES[0],
                "vod_content": "点下面的「图片」条目，会以书页翻篇模式打开，而不是播放器。",
                "vod_play_from": "图集",
                "vod_play_url": "图片$pics://" + "&&".join(IMAGES),
            }
        else:
            vod = {
                "vod_id": "v1",
                "vod_name": "演示视频",
                "vod_pic": "",
                "vod_content": "一个用于验证播放器的公开测试视频。",
                "vod_play_from": "直连",
                "vod_play_url": "正片$" + VIDEO,
            }
        return json.dumps({"list": [vod]}, ensure_ascii=False)

    def searchContent(self, key, quick, pg=1):
        return self.categoryContent("all", 1, quick, "")

    def playerContent(self, flag, id, vipFlags=None):
        if str(id).startswith("pics://"):
            return {"parse": 0, "url": id}
        return {"parse": 0, "url": id}

    def destroy(self):
        pass
