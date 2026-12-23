# 全正底面上的条件三次幂与最小响应

**条件证明，ising-c4-05。** 在 $H=\{x_3\ge1\}$ 的第一层取齐次场 $\beta_c$，即在零层全钉正。记 $\Gamma_+$ 为截断二点，$a_x^+(R)$ 为[侧顶面振幅](wall.md)，$u=(0,1)$ 是原点正上一格。采用[逐图样界](wall.md)、[两段比较 (7)–(9)](second.md)和旧稿 `a25e2032` 的[正壁位移 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/positive-wall-displacement.md)。

**结论。** 当 $x=(i,n)$、$y=(j,m)$，$n,m\ge1$，$d=|x-y|_\infty\vee1$ 时，
$$
 \begin{aligned}
    a_x^+(R)&\asymp g_n(n/R)^3 &&(1\le n\le R),\\
    \Gamma_+(x,y)&\asymp g_n g_m(nm/d^2)^3 &&(n,m\le d),\\
    \Gamma_+(x,y)&\asymp q_d &&(\min(n,m)\ge c d).
 \end{aligned}                                                       \tag{1}
$$
剩余高度可用第二行的一端取 $d$，即对全部 $x,y$ 以
$g_{n\wedge d}g_{m\wedge d}[(n\wedge d)(m\wedge d)/d^2]^3$
描述第二、三行。对 $n,m$ 一大一小的情况，若一端 $>d$ 而另一端 $<cd$，将大端在清洁区域中用 Harnack 移至高度 $d$，保持与小端相距 $d$ 量级即可。

## 从原有总和取出单点

令 $w_n$ 为高度 $n$ 的磁化，$S_n=\sum_{i\in\mathbb Z^2}\Gamma_+(u,(i,n))$。t13s [六面夹逼](../20261211-tangent-uniqueness/core/wired.md)及全尺度单臂比较给 $w_n\asymp g_n$。旧稿的第一层从零开始，换到本页即
$$
          \sum_{n\ge b} S_n\asymp g_b\qquad(b\ge2).                \tag{2}
$$
这是硬壁移一层与真实有限正场的两侧比较，只用 GHS 和正场根分量式，不要求正则变化。对 $|i|\le n$，由[点态式 (5)](second.md)，
$\Gamma_+(u,(i,n))\asymp g_n a_u^+(n)$。在 (2) 中只计 $b\le n\le2b$ 和这些站，单调性给 $a_u^+(2b)\lesssim b^{-3}$。

反过来，固定大 $L$ 使 $\sum_{b\le n\le Lb} S_n\gtrsim g_b$，这是 (2) 和滑动幂。对 $N=n+|i|$，已得的上盖与[点态式 (5)](second.md)给
$$
          \Gamma_+(u,(i,n))\le C N^{-3} g_n(n/N)^p ,
           \qquad p=1+\kappa>1.
$$
故 $b\le n\le Lb$、$|i|>M b$ 上的总和至多 $C_L M^{-1-p}g_b$。固定 $M$ 足够大吸收尾部。余部至多 $C_{L,M} b^3g_b a_u^+(b)$，证明
$$
                         a_u^+(b)\asymp b^{-3}.                    \tag{3}
$$
[两段比较 (7)–(9)](second.md)在取底面平均之前都逐图样成立。故对 $1\ll n\le t/32$，
$$
 V_+(n,t)\asymp \frac{a_u^+(t) g_t}{a_u^+(n)}
                    \asymp g_t(n/t)^3,\qquad
 \Gamma_+(z_n,z_t)\asymp g_n g_t(n/t)^3 .
$$
有限小 $n$ 直接逐点 Harnack。其余证明逐项照[二阶矩稿](second.md)中的内区 Harnack、两端分开及中转下界进行，不需要底面随机性。特别在 $n,m\le c_0d$ 时，取 $c_0$ 很小，两端振幅在固定小倍半径 $d$ 的乘积控制协方差上盖，取高度 $\asymp d$ 的清洁中转点得下盖。当有一个高度与 $d$ 可比时，这个端点本身就是中转点。得到 (1)。

## 与真实平面平均和最小值对照

任意 $|h_i|\le\beta_c$ 的第一层场，依 t13s [同号场 (4)](../20261211-tangent-uniqueness/entropy/mass.md)，两站的有效相互作用由全正时下盖。这里是说任意场下的对数交叉比**至少**为全正场值。由于有限能，二站协方差与该交叉比对数一致可比。也可以对给定 $x$ 的侧顶面接线点和 $x$ 使用同一结论，条件于接线点的两种取值，$x$ 的两种条件概率都一致离零，故磁化差与对数交叉比仍然可比。于是
$$
 \begin{aligned}
   \min_{|h|\le\beta_c} a_x^h(R)&\asymp a_x^+(R)
                      \asymp E_\pi a_x^\xi(R)^2/g_n,\\
   \min_{|h|\le\beta_c} \Gamma_h(x,y)&\asymp\Gamma_+(x,y)
                      \asymp E_\pi\Gamma_\xi(x,y)^2/(g_n g_m)
                                  \quad(n,m\le d).
 \end{aligned}                                                       \tag{4}
$$
第一行 $n\le R$。$\xi$ 来自无限体积原态，前式中取 $\inf$ 也可。最小值存在是因为场图样积紧，远壁影响由实场比较一致消失。这里不声称原二阶矩有极限振幅。

## 额外钉正第一层的任意子集

记 $\Gamma^B$ 为在全正底面的 $H$ 中再把第一层任意子集 $B$ 钉正的截断二点。对未钉的点 $x,y$，
$$
                         \Gamma^B(x,y)\asymp\Gamma_+(x,y).           \tag{5}
$$
上界是 GHS。下界把第一层除端点外都钉正，按 GHS 此时协方差最小。若两点高度均至少二，留下的正是正壁上移一层的模型，(1) 给出所需比较。若第一层上只有一枚未钉端，则它是连至第二层正上方的叶，场为有限常数。先消去这枚叶，给上方邻站留下一个至多 $\beta_c$ 的非负场。叶在给定邻站时的条件均值是邻站自旋的仿射函数，斜率一致离零。把邻站的额外场升至 $\beta_c$ 可用 GHS，故代价只为常数。若两端都是第一层且互不相邻，分别如此作即可。相邻或重合时直接用有限能及 FKG。下界对任意无限子集也成立，先固定有限子集后耗尽，或用半空间唯一性。

对位于第一层的未钉点，任意 $B$ 下它的侧顶壁振幅仍至多 $C R^{-3}$。在原半空间上将 $B$ 场提升到无穷之前，两端取根和接线壁。根的场保持有界，有效相互作用因加正场而降低，故用 (3) 即得。若接线壁也有点属于 $B$，计算给定**未钉**壁点的振幅时，先把这些已钉点作为背景，将余下端点接线。与完整接线的比较可逐步进行。有限正场时全壁任意两种记录的差，至多为全壁正负记录之差，但直接给全壁正负会覆盖其中本已指定的条件。更直接地，对已钉点维持正号，单调性把两种极端夹在只要求全壁正负的条件之间。壁内其余升场仍由同号场比较处理。后续只使用这些上盖和 (5) 的两侧界。
