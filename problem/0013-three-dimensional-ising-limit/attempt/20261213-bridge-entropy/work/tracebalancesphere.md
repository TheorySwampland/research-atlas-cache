# 圆三球上的严格单调量与迹协方差和式

## 1　结果和适用范围

采用[局部作用](entropyjumpaction.md)、[两向熵 (1)–(3)](entropyjumpvolume.md)、[指数矩上盖 (2)](entropyjumppressure.md)、[换元 (2)](tracebalancemap.md)、[慢变剖面 (3)](tracebalanceprofile.md)及所有候选输入。仍在实际非固定、局部伸缩信息有限的分支。下述均为纸面候选。

令 $V=|\mathbb S^3|=2\pi^2$，$\omega(y)=2/(1+|y|^2)$，$p_a=3-k_a>3/2$，$D=s\partial_s$。定义无边界的圆三球对数配分比
$$
        F(s)=\log E_Q\exp\left(\sum_a
             \frac{c_a s^{p_a}}{p_a}\mathcal O_a(\omega^{p_a})\right),
              \qquad s>0 .
$$
$Q$ 是本轨道的短距固定律。则
$$
 \boxed{\qquad
       \mathcal C(X_s)=\frac{DF(s)}{-c_0 V s^3},\qquad
       D\mathcal C(X_s)>0,\qquad
       \mathcal C(X_{0+})=0,\quad
       \mathcal C(X_{+\infty})=1 .
 \qquad}                                                            \tag{1}
$$
最后两符号只指沿本轨道的极限。分母严格正。这个量与选轨道上哪一个点作起始单位无关。若以 $X_s$ 为新起点，系数 $c_a$ 变为 $s^{p_a}c_a$，$c_0$ 变为 $s^3c_0$，由[局部作用 (5)](entropyjumpaction.md)。正交换基及共同磁幅度换元不改变配分比和均值，故也可用于归一化轨道。它依赖短端资料，尚未证明在实际切线紧集上有统一连续延拓。特别没有给固定律强行指定一个既为零又为一的值。

## 2　圆三球的作用及 Ward 微分

记 $z=z(y)$ 为把 $\mathbb R^3$ 放入单位圆三球的逆立体投影，度规因子为 $\omega$。定义
$$
       J_a(f)=\mathcal O_a\big((f\circ z)\omega^{p_a}\big).
$$
对有界 $f$，无穷远半径 $L$ 的二幂环次高斯代价至多 $C\|f\|_\infty L^{-p_a}$，故定义成立。由[初级场换元 (2)](tracebalancemap.md)，$J_a$ 联合律具有 $O(4)$ 不变性，任意圆球共形图的拉回在积分作用上乘其长度因子的 $p_a$ 次幂并复合测试函数。含极点的等式用上述无穷远逼近及删小球逼近传递，单点无质量。联合律关于每一大二球具有反射正性。确实可先用 $O(4)$ 旋转把该大二球送到投影前的一张过原点平面，用 $Q$ 的镜面正性，半球内各场都能由该侧磁资料恢复。

以 $E_s$ 表按 $F(s)$ 中的指数作用倾斜后的期望，令
$$
       T_s(f)=\sum_a c_a s^{p_a}J_a(f),\qquad
       U_s(f)=\sum_a p_a c_a s^{p_a}J_a(f).
$$
此倾斜仍 $O(4)$ 不变并反射正。因为作用是任一半球内作用与其反射之和，赤道可删，指数有任意阶矩。由同样的次高斯性，$F$ 在 $s>0$ 实解析，且
$$
       DF=E_s T_s(1),\qquad
       D^2F=E_s U_s(1)+\operatorname{Var}_s T_s(1).
$$

对圆三球坐标 $z_i$，$1\le i\le4$，存在一族共形自同构，其长度因子为
$\lambda_t(z)=(\cosh t+z_i\sinh t)^{-1}$。这由立体投影的伸缩并旋转坐标直接得到。在配分比中令 $s$ 变为逐点的 $s\lambda_t(z)$，由换元配分比恒定。对 $t$ 二次微分，用 $\partial_t\log\lambda_t|_0=-z_i$，$\partial_t^2\log\lambda_t|_0=z_i^2-1$，得
$$
       0= E_s U_s(z_i^2)+E_s T_s(z_i^2-1)
                              +\operatorname{Var}_s T_s(z_i).
$$
四式相加即有
$$
 \boxed{\begin{aligned}
     D(D-3)F(s)&=B(s),\\
     B(s)&=\operatorname{Var}_s T_s(1)
                        -\sum_{i=1}^4\operatorname{Var}_s T_s(z_i).
 \end{aligned}}                                                     \tag{2}
$$
这是由真实联合概率律定义的差，包含所有接触项。其正性需要进一步证明，单用两份方差分别非负不够。

## 3　严格正性

将 $T_s$ 以圆球半径 $\epsilon$ 的均匀归一球帽平滑，所得随机函数记作 $t_\epsilon(z)$，协方差为 $C_\epsilon(z,w)$。若两中心的球面距离大于 $2\epsilon$，交换二者的正交镜射也交换两球帽，并将它们分在两侧。反射正性用于减去期望后的球帽读数，给
$$
                     C_\epsilon(z,w)\ge0.
$$
在更近处有 $|C_\epsilon|\le C_s\epsilon^{-2h}$。确实将球帽旋至固定坐标片，$Q$ 下小球积分的四次范数至多 $C\epsilon^{3-h}$，倾斜密度二次矩有限。因此所有近对积分绝对值至多 $C_s\epsilon^{3-2h}\to0$。用 $dz$ 表圆球体积，得到
$$
        B(s)=\lim_{\epsilon\downarrow0}\int
             (1-z\cdot w) C_\epsilon(z,w)\,dz\,dw\ge0 .             \tag{3}
$$
等式由常数和坐标函数经球帽平滑分别保持常数和乘一个趋一的数。

若 (3) 为零，对任意两支撑互离的连续测试 $f,g$，其支撑乘积上 $1-z\cdot w$ 有严格正下界。故 $\operatorname{Cov}_s(T_s(f),T_s(g))=0$，用任意连续窗的球帽平均一致逼近即可。再取圆球光滑单位分割为 $O(l^{-3})$ 枚半径 $l$ 的片，分成固定有限色使同色互离。各片二次范数至多 $C_s l^{3-h}$，同色居中项正交，故 $\operatorname{Var}_s T_s(1)\le C_s l^{3-2h}\to0$。这将使 $T_s(1)$ 为常数。因有限作用倾斜与原律等价，它在 $Q$ 下亦为常数。但 $Q$ 下正交初级场二点为对角的 $|z-w|^{-2k_a}$，由平直二点及换元，积分无接触质量由相同的小片上盖。最高非零系数使方差严格正。矛盾，故 $B(s)>0$。

这一步将表面看似不定的零阶与一次球谐方差差值，转为对每对分离位置可用的反射正性。它不依赖不同初级场间在运动律下协方差的符号。

## 4　归一化与总量

有
$$
                    \lim_{s\to\infty}\frac{F(s)}{s^3}
                             =-\frac{c_0}{3}V .                    \tag{4}
$$
由 $Q$ 固定性，将空间坐标放大 $s$ 后，$F(s)$ 是[慢变剖面](tracebalanceprofile.md)中 $P_s[\omega]$。需去掉该稿的紧支限制。令 $u_T=\omega\chi_T$，其中光滑截断在 $B_T$ 为一，$B_{2T}$ 外为零，值在 $[0,1]$。记两作用差为 $H$。反演 $y\mapsto s^2 y/|y|^2$ 保持 $\omega(y/s)$ 乘相应长度因子后的值，因为
$$
              \frac{s^2}{|y|^2}\,\omega\big(sy/|y|^2\big)
                           =\omega(y/s).
$$
故 $H$ 在 $Q$ 下与支在 $B_{s/T}$、各系数一致有界的低场积分同律。由[压力 (2)](entropyjumppressure.md)，
$$
           \log E_Q e^{N|H|}\le C_N(1+(s/T)^3)
$$
对每个固定 $N>0$，$T\ge1$。两份整作用各在 $B_s$ 内外拆开，外侧反演，内侧照旧，Cauchy 不等式及同一上盖给两份作用的二倍剂量对数矩皆为 $O(s^3)$，$s\ge1$，一致于 $T$。故两倾斜律相对 $Q$ 的熵至多 $C s^3$，用配分凸性及原均值零。两对数配分差夹在这两份律下 $H$ 的均值之间，绝对值至多
$$
                \frac{C s^3+C_N(1+(s/T)^3)}{N}.
$$
依次送 $s,T,N$ 至无穷，对 $u_T$ 用[慢变剖面 (3)](tracebalanceprofile.md)，再用 $\int\omega^3=V$ 得 (4)。

最后 $s^{-3}DF(s)$ 按 (2)–(3) 严格递增。小 $s$ 时初级场在 $Q$ 下中心化，次高斯展开给 $DF(s)=O(s^{2(3-h)})=o(s^3)$。大 $s$ 时由 (4) 及单调性，其极限恰为 $-c_0 V$，可对 $DF$ 在 $[s,2s]$ 按 $d\log s$ 积分夹逼。这证明 (1)，并得到精确总量
$$
        \boxed{\qquad
            \int_0^\infty B(s)\,\frac{ds}{s^4}=-c_0 V .
        \qquad}                                                     \tag{5}
$$
体积系数在此提供了整条轨道的有限预算。它的尺度单位由短端固定律及低场作用提供。尚缺的跨轨道步骤是把这份预算或它的严格损失放到同一个原格标尺下，特别是处理有限信息分支趋近固定端时短端记忆的丢失，以及无有限信息的分支。本稿没有证明普适固定点自由能的单调性。
