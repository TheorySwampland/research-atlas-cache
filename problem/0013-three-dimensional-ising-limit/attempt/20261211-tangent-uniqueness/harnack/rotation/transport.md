# 二次位置首态的无条件转动误差

取[位置首态](ground.md)、[保正标记传递](domain.md)、[二次位置图估计](radial.md)、主端[推进公式 (2)](../../shell/ground/boost.md)及各项候选输入。仍在任意实际磁切线上，$A$ 为平行面生成元，$P_t=e^{-tA}$，$S_t=e^{-tK}$ 为不变速标记传递，$J_i$ 为有号刚体转动。记
$$
     B_{r,x}=r^{-1}D^*(r^2+|y-x|^2)D,\qquad
     B_{r,x}v_{r,x}=\lambda_r v_{r,x},
        \qquad v_{r,x}=\tau_x v_r .
$$
$v_r$ 为方位不变的中心化实单位底态，$D v_r\ge0$，$1<c\le\lambda_r\le C$。记 $d=|x|$，
$$
     F(t,d)=\langle v_r,P_t v_{s,x}\rangle,
         \qquad l(t,d)=-\partial_t F(t,d) .
$$
以下不假定 $J_i v_r=r\partial_i v_r$。$t\ge0$，$r,s>0$。

## 一阶矩

有 $F,l\ge0$，并且
$$
    \boxed{\qquad
       |d\,l(t,d)+t\,\partial_d F(t,d)|
            \le (\sqrt{r\lambda_r}+\sqrt{s\lambda_s})
                                      \sqrt{F(t,d)l(t,d)} .
         \qquad}                                                     \tag{1}
$$
这是一条带误差的时空转动关系，误差系数在两半径都趋零时消失。证明只用真实推进关系、正性和二次位置本征方程。写 $b=D v_r$、$b'=D v_{s,x}$。对于标记位置的任意有界非负函数 $a,c$，考虑正双线性配对
$$
                         \langle a b,S_t(c b')\rangle .
$$
其总量即 $l$，由 $D P_t=S_tD$ 及 $S_t$ 保正。$F$ 在无穷时间趋零，故非负。两端分别有
$$
  \int |y|^2 b\,S_t b'\,d\mu
               \le r\lambda_r F,\qquad
  \int |z-x|^2 b'\,S_t b\,d\mu
               \le s\lambda_s F .                                   \tag{2}
$$
确实 $P_t v_{s,x}$ 仍在 $B_{r,0}$ 型域，由[加权传播 (2)](propagation.md)对固定 $t$ 取位置一次权即可，另一端同理。用本征式分别作测试，舍去 $r^2 l,s^2 l$ 即得。

令 $I_1=\int y b S_t b'\,d\mu$，$I_2=\int z b' S_t b\,d\mu$，两者均为二维向量。按[推进公式 (2)](../../shell/ground/boost.md)，
$$
       I_1-I_2
            =\langle v_r,(J P_t-P_tJ)v_{s,x}\rangle
            = t\nabla_x F(t,|x|) .
$$
第一步用两端各自的推进域和位置乘法配对，不要求 $L_{|y|^2}$ 与 $P_t$ 有算子域交换。由 (2) 及 Cauchy，
$$
              |I_1|+|I_2-x l|
                       \le (\sqrt{r\lambda_r}+\sqrt{s\lambda_s})\sqrt{F l}.
$$
这就给 (1)。正时间导数和水平导数存在，$t=0$ 也可取右导数，见[水平解析性 (2)–(3)](../../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md)及[二次位置图估计 (1)](radial.md)。

## 单一半径的质量

以下取 $r=s$，写 $F_r,l_r$。设
$$
              M_r(L)=\int_{|x|\le L}F_r(0,|x|)\,d^2x .
$$
$F_r(0,\cdot)$ 非负、正定、原点为一，故 $M_r(L)>0$，$M_r(L)\le\pi L^2$。任意 $L\ge a>0$ 都有
$$
                           M_r(L)\le C(L/a)^2 M_r(a).              \tag{3}
$$
事实上对每个半径 $a/4$ 的平移圆片，其积分被同中心两枚半径 $a/2$ 圆片示性卷积的平移所盖，系数 $C/a^2$。卷积配对的最大值在中心位移零处，因为是同一平移平均的内积。该值至多 $C a^2 M_r(a)$。用 $O((L/a)^2)$ 个小片覆盖即可。

对任意 $0<\epsilon<L$，有
$$
       \boxed{\quad
        \int_{\epsilon<|x|\le L}
             [F_r(0,|x|)-F_r(t,|x|)]\,d^2x
                 \le C(t^2+r t)\epsilon^{-2} M_r(L).
              \quad}                                                  \tag{4}
$$
取 $e\in[\epsilon/2,\epsilon]$ 使 $F_r(0,e)\le C M_r(L)/\epsilon^2$。以 $a$ 表径向变量，(1) 给
$$
  I=\int_e^L a l_r(t,a)\,da
    \le t[F_r(t,e)-F_r(t,L)]
                 +C\sqrt{r I}\left(\int_e^L F_r(t,a)\frac{da}{a}\right)^{1/2}.
$$
利用 $0\le F_r(t,a)\le F_r(0,a)$，吸收 $I/2$ 得
$I\le C(t+r)M_r(L)\epsilon^{-2}$。再按时间积分即得 (4)。在内片只用非负性，费用至多 $M_r(\epsilon)$。

## 伸缩换元

取 $b>0$，$X_{[b]}=X(b\,\cdot)/g_X(b)$。用单调方向、单重性及二次位置型换元，在新切线的 $v_{r/b,x/b}$ 恰对应原切线的 $v_{r,x}$。因此
$$
       F_{r/b}^{X_{[b]}}(t,d)=F_r^X(bt,bd),\qquad
       M_{r/b}^{X_{[b]}}(L)=b^{-2} M_r^X(bL) .                      \tag{5}
$$
这只用同一切线改变坐标和磁单位。没有设 $X_{[b]}=X$。
