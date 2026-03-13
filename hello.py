print("안녕하세요! 파이썬 공부를 시작합니다.")
name = "서희"
print(f"{name}님, 환영합니다!")
import json
import random
import os

class GameMaster:
    def __init__(self):
        self.filename = "savegame.json"
        self.data = {
            "name": "", "job": "백수", "level": 1, "exp": 0,
            "gold": 500, "hunger": 50, "inventory": []
        }
        self.load_game()

    def save_game(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=4)
        print("💾 게임이 안전하게 저장되었습니다.")

    def load_game(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r", encoding="utf-8") as f:
                self.data = json.load(f)
            print(f"📂 {self.data['name']}의 데이터를 불러왔습니다!")
        else:
            self.data["name"] = input("새로운 캐릭터의 이름을 입력하세요: ")

    def show_status(self):
        d = self.data
        print(f"\n--- 🏠 {d['name']}의 정보 ---")
        print(f"직업: {d['job']} (Lv.{d['level']}) | 경험치: {d['exp']}/100")
        print(f"자산: {d['gold']}G | 허기: {d['hunger']}/100")
        print(f"가방: {d['inventory']}")
        print("---------------------------")

    def shop(self):
        print("\n🛒 [상점] 1.빵(100G) 2.비타민(200G) 3.취소")
        choice = input("구매할 아이템: ")
        if choice == '1' and self.data['gold'] >= 100:
            self.data['gold'] -= 100
            self.data['inventory'].append("빵")
            print("🍞 빵을 가방에 넣었습니다.")
        elif choice == '2' and self.data['gold'] >= 200:
            self.data['gold'] -= 200
            self.data['inventory'].append("비타민")
            print("💊 비타민을 가방에 넣었습니다.")

    def use_item(self):
        if not self.data['inventory']:
            print("🎒 가방이 비어 있습니다.")
            return
        print(f"🎒 가방 목록: {self.data['inventory']}")
        item = input("사용할 아이템 이름 입력: ")
        if item in self.data['inventory']:
            self.data['inventory'].remove(item)
            if item == "빵": self.data['hunger'] = max(0, self.data['hunger'] - 30)
            elif item == "비타민": self.data['exp'] += 20
            print(f"✨ {item}을(를) 사용했습니다!")
        else:
            print("아이템이 없습니다.")

    def change_job(self):
        if self.data['level'] >= 3 and self.data['job'] == "백수":
            print("\n🎓 전직 가능! 1.개발자 2.전사")
            choice = input("선택: ")
            self.data['job'] = "개발자" if choice == '1' else "전사"
            print(f"🎉 {self.data['job']}(으)로 전직했습니다!")

    def check_ending(self):
        if self.data['level'] >= 10:
            print(f"\n🎊 --- 엔딩: {self.data['name']}의 전설 ---")
            if self.data['job'] == "개발자":
                print("💻 구글을 뛰어넘는 IT 기업의 의장이 되었습니다!")
            elif self.data['job'] == "전사":
                print("⚔️ 드래곤을 물리치고 왕국의 영웅이 되었습니다!")
            else:
                print("🌟 평범하지만 행복한 삶을 살게 되었습니다.")
            
            if os.path.exists(self.filename): os.remove(self.filename)
            return True
        return False

# --- 메인 실행 ---
game = GameMaster()
while True:
    game.show_status()
    if game.check_ending(): break
    
    print("\n1.알바 2.상점 3.가방 4.저장/종료")
    cmd = input("행동 선택: ")
    
    if cmd == '1':
        game.data['gold'] += 150
        game.data['exp'] += 25
        game.data['hunger'] += 20
        print("👷 열심히 일해서 경험치와 골드를 얻었습니다!")
        if game.data['exp'] >= 100:
            game.data['level'] += 1
            game.data['exp'] = 0
            print("🆙 레벨 업!")
            game.change_job()
    elif cmd == '2': game.shop()
    elif cmd == '3': game.use_item()
    elif cmd == '4':
        game.save_game()
        break

    if game.data['hunger'] >= 100:
        print("💀 배고픔을 견디지 못하고 쓰러졌습니다... (게임 오버)")
        if os.path.exists(game.filename): os.remove(game.filename)
        break