from PIL import Image

ITEMS = ["투명 페트병", "플라스틱 용기", "캔(금속)", "유리병", "종이", "종이팩(우유팩)", "비닐", "스티로폼"]
GUIDANCE = {
    "투명 페트병": "내용물을 비우고 헹군 뒤 라벨을 떼고, 찌그러뜨려 뚜껑을 닫아 투명 페트병 전용 수거함에 배출",
    "플라스틱 용기": "내용물을 비우고 헹군 뒤, 라벨 등 다른 재질을 제거하고 배출",
    "캔(금속)": "내용물을 비우고 헹군 뒤, 가능하면 찌그러뜨려 배출",
    "유리병": "내용물을 비우고 뚜껑을 분리해 배출. 깨진 유리는 신문지 등에 싸서 종량제 봉투에 배출",
    "종이": "테이프·스프링 등 이물질을 제거하고 펴서 묶어 배출. 코팅지·영수증은 일반쓰레기",
    "종이팩(우유팩)": "내용물을 비우고 헹궈 펼쳐 말린 뒤 일반 종이와 분리해 배출",
    "비닐": "내용물을 비우고 이물질을 제거해 배출. 심하게 오염된 비닐은 종량제 봉투에 배출",
    "스티로폼": "테이프·라벨 등을 제거하고 깨끗한 것만 배출. 음식물 등으로 오염된 것은 종량제 봉투에 배출",
}

_pipeline = None
def classify_image(image: Image.Image):
    global _pipeline
    try:
        if _pipeline is None:
            from transformers import pipeline
            _pipeline = pipeline("zero-shot-image-classification", model="openai/clip-vit-base-patch32", device=-1)
        results = _pipeline(image, candidate_labels=ITEMS)
        top = [{"item": x["label"], "confidence": round(float(x["score"]) * 100, 1)} for x in results[:3]]
    except Exception as exc:
        raise RuntimeError(f"모델을 준비하지 못했습니다: {exc}") from exc
    best = top[0]
    return {"top": best, "candidates": top, "guidance": GUIDANCE[best["item"]], "low_confidence": best["confidence"] < 55}
