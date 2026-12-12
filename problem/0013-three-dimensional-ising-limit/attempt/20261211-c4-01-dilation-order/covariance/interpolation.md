# 从可比较的非负子窗延拓

Lacia，`ising-c4-01`。[有号窗稿](sign.md) 及[整行稿](row.md) 的共同推论，铁磁图。这里给出在正实场没有鬼点余量时仍可取用的估计。$v\ge0$ 在首根前，$C=\Gamma^G(i v)$，$H\ge0$。记 $P_G(x)=\log M_G(x)$，$x$ 为实场。若 $0\le a\le H$ 满足
$$
               R_D(a,v)\le R_G(a,v)\quad (D\subset G),            \tag{1}
$$
则对所有 $|h|\le H,|w|\le v$ 有
$$
   |\Gamma_{ij}(h+i w)| R_G(h,w)^2
         \le C_{ij} R_G(a,v)^2\,
                   \exp\{C(H,H)-C(a,a)\}.                         \tag{2}
$$
可行的 $a$ 包含下列三类。

* [自由鬼点条件](ghost.md) $\phi_G(a,v)\le\pi/2$。
* [两站条件](pair.md)，即 $a$ 支在至多两站。
* $a=c v$，$c\ge0$ 任意。此时对 $s\ge0$，
  $$
        T_D(s)=M_D(\sqrt s v)/M_G(\sqrt s v)
  $$
  完全单调，用 [t13t 删图末节](../../20261211-conformal-locality/choice/magnetic/delete.md)。按[同向剂量稿](ray.md)的论证，$|T_D((c+i)^2)|\le T_D(c^2-1)\le T_D(-1)$。这正给 (1)。

证明 (2) 只需注意[整行稿 (1)](row.md)给
$$
    \partial_{x_j}\log R_D(x,v)
        = \Re m_j^D(x+i v)\le C^D_j(v) x \le (Cx)_j,\qquad x\ge0.
$$
从 $a$ 积分到 $H$ 后用 (1)，再代入[有号窗 (1)](sign.md)。

特别在 $h=H,w=v$ 时，
$$
  |\Gamma_{ij}(H+i v)|\le
    C_{ij}\exp\{C(H,H)-C(a,a)-2P_G(H)+2P_G(a)\}.                   \tag{3}
$$
由 [c4-09 实磁化下盖 (1)](../../20261211-ising-c4-09/coefficient/minimum.md)，沿 $a$ 至 $H$ 积分有
$\log R_G(H,v)-\log R_G(a,v)\ge P_G(H)-P_G(a)$，故 (3) 成立。右端指数从 $a=0$ 向上增大子窗时非增，用 $m(x)\le G x\le Cx$。若 $a=H$，正好恢复精确上盖。

沿实际切线，(2)–(3) 适用于满足第一类或第三类条件的光滑紧支子窗和任意两枚非负光滑紧支探测窗。格胞积分保持所用次序与比例，第一类等号可先缩小 $v$，用[鬼点稿](ghost.md)末节的极限。这里所用 $P,C,R$ 分别是同一单位同一切线的压强、纯虚场截断二点和配分模比。两站条件本身不能给出非平凡的体窗。

## 两项加强

若 (1) 进一步有 $R_D(a,v)/M_D(a)\le R_G(a,v)/M_G(a)$，则 (2)–(3) 中指数以外的因子 $C_{ij}$ 可换为
$$
                         \Gamma_{ij}(a)+C_{ij}-G_{ij}.
$$
这由[有号窗稿 (8)](sign.md)前的计算直接得到，特别适用于第一类。若 $0\le r\le1$ 且 $v\le r a$，则由[实部占优稿 (4)](sector.md)后的逐键和孤站积分，
$$
       \log R_G(a,v)-\log R_D(a,v)
              \ge\eta(r) A_D(a)+\log[M_D(i v)/M_G(i v)] .
$$
这里 $A_D=\log M_G-\log M_D$。故 (1) 成立，且 $C_{ij}$ 在 (2)–(3) 中可换为 $G_{ij}^{1-\eta}\Gamma_{ij}(a)^\eta$，因为 $[M_D(i v)/M_G(i v)]^2$ 恰被上式最后一项抵消，再用[实部占优稿 (5)](sector.md)的凹性。对两枚非负探测窗总和使用 Hölder 即得同一形式。这一项允许先扣去全部虚窗附近的实强度，再给其余实窗计费。
