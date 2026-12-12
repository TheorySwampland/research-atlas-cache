# 在一份光荷的移动上端同时保留两支

ising-max-07，Lacia。固定题定模型任一实际切线及增广网，去真空。沿用[复推进 (1)–(6)](strip.md)（28900937）的坐标、$A=Q_+,\, B=Q_-$ 和候选输入，加用 t16y [平方根传播 (1)–(5)](../../20261211-scale-rigidity/traceprobe/tube.md)（ca6ada9b）和 12 [单向锐谱 (1)](../../20261212-ising-12-scale-flow/sharp.md)（667bbbeb）。$4ab=k^2+M^2$。与 t16v 的[双号等距](../../20261211-tangent-uniqueness/shell/arrival/inner.md)区别是本页沿 $\sqrt b$ 走，使用**真两向谱交**，直接在原空间上有普通参数极限。

## 双号极限

记
$$
  F_{l,m}=\mathbf1_{A\le l^2}\wedge \mathbf1_{B\le m^2},
       \quad 0<l\le\infty,\quad 0\le m<\infty,\qquad
  T_m=e^{2im\sqrt b}.
$$
$l=\infty$ 表只留 $B$ 的上端。两份物理空间之和中置
$$
 \begin{aligned}
    L_m(x_+,x_-)&=T_{-m}x_++T_m x_-,\\
    \mathcal R_l&=
       \overline{\operatorname{span}}\{
         (T_d v,T_{-d}v):v\in\operatorname{ran}F_{l,d},\
                                                 0\le d<\infty\},\\
    R_l&=\operatorname{Proj}_{\mathcal R_l}.
 \end{aligned}
$$
那么对每个固定 $l$ 和每个固定 $x=(x_+,x_-)$，
$$
 \boxed{\quad
       \|F_{l,m} L_m x-L_m R_l x\|\longrightarrow0 ,
                          \qquad m\to+\infty .\quad}                \tag{1}
$$
特别 $L_m^*F_{l,m}L_m$ 弱趋 $R_l$，$\|F_{l,m}L_m x\|^2\to\|R_l x\|^2$。对 $x\perp\mathcal R_l$，左边在 (1) 对每个 $m$ 就是零。没有对任意变化的 $x$ 断言一致逼近。

证明。$L_m^*v=(T_m v,T_{-m}v)$，故 $x\perp\mathcal R_l$ 时 $F_{l,m}L_m x=0$。若 $x=(T_d v,T_{-d}v)$ 是一枚生成元，$m\ge d$ 时
$$
          L_m x=2\cos(2(m-d)\sqrt b)\,v\in\operatorname{ran}F_{l,m}.
$$
确实 $A$ 与 $b$ 强对易，$\sqrt B$ 的上端增加至多 $m-d$，也可在 $a$ 标架用 $2\sqrt b=\sqrt{k^2+M^2}/\sqrt a$ 的速度一。由 $\|L_m\|\le\sqrt2$ 就得 (1)。再用 $T_{2m}\rightharpoonup0$，因为外变量 $db/b$，于是 $L_m^*L_m\rightharpoonup1$，余式成立。特别波与其逆序分量之间的交叉项不可事先略去。

## 一份闭图

$R_l$ 随 $l$ 递增且
$$
               R_l\uparrow R_\infty\qquad(l\to\infty) .              \tag{2}
$$
这用 12 的单向锐谱，先固定 $d$，在 $B\le d^2$ 的真低谱内由同时有界的波逼近。又因 $T_m$ 与 $A$ 强对易，
$$
       \mathcal R_l\subset
       \mathcal R_\infty\cap
           (\mathbf1_{A\le l^2}\mathcal H)^{\oplus2}.
$$
对任意有限 $l$ 还有
$$
 \boxed{\qquad
    (x_+,x_-)\in\mathcal R_l
     \quad\Longrightarrow\quad
    e^{-2il\sqrt a}x_+\in\operatorname{Dom} e^{-2\pi K},
          \qquad e^{-2\pi K} e^{-2il\sqrt a}x_+
                                  =e^{2il\sqrt a} x_- .
          \qquad}                                                   \tag{3}
$$
对每份生成元就是复推进 (1)，取和后用闭性。于是两槽各自的投影在 $\mathcal R_l$ 上均单射，而且对每份非零 $u$，
$$
   \lim_{m\to\infty}\|F_{l,m}T_{\mp m}u\|^2
      =\|R_l(\ldots,u,\ldots)\|^2 <\|u\|^2 .
$$
这里 $u$ 放在对应的单槽。若有等号，则单槽向量本身在图中，违反单射。进一步可对第一槽写
$$
    (R_l)_{++}\ \le\
       e^{2il\sqrt a}(1+e^{-4\pi K})^{-1}e^{-2il\sqrt a}.           \tag{4}
$$
这只是 (3) 的完整图投影的第一块。对第二槽反号。与 $l$ 同时趋无穷的结论须另证。

## 去掉另一端的几何读数

在 $B$ 适配标架中令
$$
     \mathcal H=L^2(\mathbb R_+,da/a;\mathcal D),\qquad
     \mathcal D=L^2(\mathbb R,dk;\mathcal K),\qquad
     h=\sqrt{k^2+M^2},\quad r=\sqrt{Y^2+\Lambda^2},\quad Y=i\partial_k .
$$
这里内部算子用反向标架搬运后的版本。$B=a r^2,\ 2\sqrt b=h/\sqrt a$。在 $\mathcal D^{\oplus2}$ 上置
$$
       \mathcal Z=
       \overline{\operatorname{span}}\{(e^{ith}u,e^{-ith}u):
                         t>0,\quad u\in\mathbf1_{r\le t}\mathcal D\} .
$$
则
$$
 \boxed{\qquad
       \mathcal R_\infty=L^2(\mathbb R_+,da/a;\mathcal Z).
        \qquad}                                                     \tag{5}
$$
因固定 $d>0$ 时用 $t=d/\sqrt a$ 正是生成元的两份条件。对正有理 $d$ 同时取零配对，在几乎每个 $a$ 已能令 $t$ 从上趋近任一正实数，因指数强连续且支撑随 $t$ 放宽。用正交补即得。特别
$$
 (u_+,u_-)\in\mathcal Z^\perp
    \ \Longleftrightarrow\
      \mathbf1_{r\le t}(e^{-ith}u_++e^{ith}u_-)=0
                                         \quad(t>0).
$$
下页用同一份 $\mathcal Z$ 读整未来锥。这里 $r,h$ 未作联合谱演算。
