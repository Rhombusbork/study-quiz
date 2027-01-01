"""도구 시험용 보기 (덱·학습지로 내보내지 않는다). SN2 한 단계."""
from schema import mech, mol, step

THEME = dict(id="S00", name="도구 시험", section="", pages="", reactions=[], left_out=[], concepts=[], facts=[], mechanisms=[
    mech("S00-m1", "메실레이트를 브로민화물로 바꾸기", "NaBr", cond="DMF", steps=[
        step("Br⁻가 이탈기 반대쪽에서 탄소를 공격", "SN2",
             [mol("[Br-:1]", "Br⁻ (친핵체)", {1: "nu"}, reagent=True),
              mol("[CH3:6][CH2:5][C@H:2]([CH3:7])[O:3][S:4](=[O:8])(=[O:9])[CH3:10]", "O가 붙은 C = 친전자 자리", {2: "e", 3: "lg"}, turn=(2, 3))],
             [mol("[CH3:6][CH2:5][C@@H:2]([CH3:7])[Br:1]", "2-브로모뷰테인", {1: "nu", 2: "e"}, turn=(1, 2)),
              mol("[O-:3][S:4](=[O:8])(=[O:9])[CH3:10]", "메실레이트 (이탈기)", {3: "lg"})],
             [(1, 2), ((2, 3), 3)],
             say="Br⁻의 전자쌍이 C로 가는 동시에 C–O 결합 전자는 O로 떠난다",
             why="메실레이트는 음전하가 O 세 개에 퍼져 안정하다 → 잘 떠난다",
             stereo="(S)→(R) 반전. Br⁻가 이탈기 반대쪽에서 들어온다"),
    ]),
])
