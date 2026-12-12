# 首态平均的磁场短时模

沿用[短时间稿 (1)–(8)](short.md)、[正磁窗稿 (1)](probe.md)和另一条路线的[时空转动误差 (1)–(5)][transport]及上游候选输入。这里把径向积分分段，得到与面磁窗二点增量相同量级的上盖。在[另一份短时稿 (1)][window]的前提下，可直接从该稿的近对角估计出发；下文也给从[正磁窗稿](probe.md)取得它的独立论证。

## 结论

写 $a_r(s)=\langle v_r,h_s\rangle$，$h_s$ 如[正磁窗稿](probe.md)，$g(s)$ 为磁二点平方根。取单位距磁二点归一，即 $g(1)=1$。$f$ 是固定有界紧支面权，可有号。置
$$
            Z_r(f)=\frac1{a_r(1)}\int f(x)v_{r,x}\,d^2x ,
                       \qquad 0<r\le1 .
$$
在所有实际切线及 $0<t\le1$ 上一致有
$$
  \boxed{\quad
    \langle Z_r(f),(1-P_t) Z_r(f)\rangle
           \le C_f\,t(t\vee r)\, g(t\vee r)^2
           \le C'_f\,t^2g(t)^2\le C''_f t^{2-2\beta}.
          \quad}                                                     \tag{1}
$$
$\beta<3/4$ 为磁滑动幂上端。常数允许依赖支撑的固定上界和 $f$ 的上确界。对[短时间稿](short.md)中的非负非零 $f$，由该稿 (7) 可把 $Z_r(f)$ 换成单位向量 $w_r(f)$。取导数亦得 $\|D Z_r(f)\|_2^2\le C_f r g(r)^2$。

## 平移核

记
$$
            K_t(x)=\langle v_r,P_t v_{r,x}\rangle,\qquad
            M(d)=\int_{|x|\le d}K_0(x)\,d^2x .
$$
$K_t$ 径向且 $0\le K_t(x)\le K_0(x)$，见[转动误差稿][transport]。对任意固定 $L\ge1$，
$$
       c a_r(1)^2\le M(1)\le C a_r(1)^2,\qquad
       M(d)\le C_L d^2 g(d)^2 a_r(1)^2\qquad(r\le d\le L).           \tag{2}
$$
事实上 $M(d)\le C d^{-2} F_{2d}$，因边长 $2d$ 的方片与平移不超过 $d$ 的自身重合面积至少为 $d^2$，$F_{2d}$ 取[短时间稿 (5)](short.md)的记号。对 $2d\le1$，用该式及 $a_r(2d)\le C g(2d) a_r(1)$，得第二式。对 $d$ 在固定正紧区间内，$F_{2d}\le C_L a_r(1)^2$ 来自[该稿 (7)](short.md)，故同样成立。选一枚直径小于一、正面积的固定方片，其平移积分的二次范数平方至多为面积乘 $M(1)$，另一方面至少为 $c a_r(1)^2$，得第一式。若从[另一份短时稿 (1)][window]出发，以 $M(1)$ 取代右端的 $a_r(1)^2$，第二式在 $d\le1$ 时直接成立，$d\ge1$ 用[转动误差稿 (3)][transport]。这条路线对以 $\sqrt{M(1)}$ 归一的平均独立成立。

## 按距离积分

令 $u=t\vee r$。在 $u<|x|\le L$ 中按 $d=2^j u$ 取二幂环。将[转动误差稿 (4)][transport]的两个半径分别取 $d,2d$ 得
$$
 \begin{aligned}
    \int_{u<|x|\le L}(K_0-K_t)\,d^2x
       &\le C(t^2+rt)\sum_{d\le L} d^{-2} M(2d)\\
       &\le C_L t u\,a_r(1)^2 \sum_{d\le L} g(d)^2
        \le C'_L t u\,g(u)^2 a_r(1)^2 .
 \end{aligned}
$$
最后是二幂和，用 $g(d)/g(u)\le C(u/d)^\alpha$，$\alpha>1/2$。对 $|x|\le u$，若 $t\ge r$，直接用 $M(t)$ 和 (2)。若 $t<r$，按[转动误差稿 (2) 前后的本征方程][transport]，保留原来舍去的常数权得
$$
                     r^2(-\partial_s K_s(x))\le r\lambda_r K_s(x).
$$
所以该区积分至多 $C(t/r)M(r)\le C tr g(r)^2 a_r(1)^2$。现在取 $L$ 大于面权的支撑直径，用 $|\int f(y)\overline{f(y+x)}\,d^2y|\le\|f\|_2^2$ 得 (1) 第一式。$t<r$ 时，
$$
               \frac{r g(r)^2}{t g(t)^2}
                              \le C(t/r)^{2\alpha-1}\le C.
$$
这给第二式，再用滑动幂上端。$t\downarrow0$ 后按谱定理得梯度二次界。

## 两条证明的关系

[另一条路线][window]先由[时空转动误差][transport]把短时损失归于近对角质量，再选最集中尺度，用[变化切线的二次位置紧性][compact]和远磁窗下盖排除集中。[正磁窗稿](probe.md)则先由首态的正梯度在所有外读数上得到物理半群范数上盖，再用[短时间稿 (3)–(6)](short.md)从分离方片的演化回到近对角。后者取得 (2) 不用三面投影与变化切线的预紧。本页仅在已知 (2) 后调用转动误差的径向截断，不以任何一条短时结论证明自己的前件。

[transport]: ../../harnack/rotation/transport.md
[window]: ../../harnack/rotation/window.md
[compact]: ../../harnack/rotation/compact.md
