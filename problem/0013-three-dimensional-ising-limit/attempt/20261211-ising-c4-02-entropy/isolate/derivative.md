# 切楔极限中盘的模平方根一阶恰为两侧之和

ising-02（t17d），Lacia。固定[偏心磁点 (1)–(5)](cap.md)及[两侧下盖 (1)–(8)](tangent.md)的三维临界 Ising 模型、同一条实际磁切线、增广网和候选前提。另用[半圆稿的条带反射](../front/orbit.md#把盘的实性移到条带中线)及[模图的嵌套收敛](../domain.md#嵌套与收敛)。前三篇所读 Git blob 为 abb81122、36e097d4、ac3f78e9。此处在盘被大幅推进后读出一侧截锥的**固定**模参数，给上一个下盖的反向不等式。

## 结果

仍用 $u=t-x,\ v=t+x,\ y$，$W=\{u<0<v\}$，$D_c=W_c^+\cap W_c^-$ 为以 $x=1/(2c)$ 为心、半径 $1/(2c)$ 的开盘所张成的菱形。$K_A=-\log\Delta_A/(2\pi)$。令 $f$ 是任意固定的实光滑紧支时空窗，$\operatorname{supp}f\Subset W$，$\xi=\Psi(f)$ 是磁场的相应真空波。写
$$
          \Gamma_A(f)=\|\Delta_A^{1/4}\xi\|^2,
                  \qquad \eta=\Delta_W^{1/4}\xi .
$$
也允许 $f$ 是固定有限个内点的实点质量线性组合，$\Gamma_A,\eta$ 按小窗极限。取 $c$ 充分小。则
$$
 \boxed{\begin{aligned}
    \Gamma_{D_c}(f)
        &=\Gamma_{W_c^+}(f)+\Gamma_{W_c^-}(f)-\Gamma_W(f)+o(c)\\
        &=\|\eta\|^2+2c\big(\|\sqrt Q\eta\|^2+
                                  \|\sqrt Q\,\mathsf T\eta\|^2\big)+o(c).
 \end{aligned}}                                                     \tag{1}
$$
这里 $\mathsf T$ 是时间反射，$Q=b(Y^2+\Lambda^2)$ 与偏心点稿相同。特别取 $p_d=(0,d,0)$ 和 $\tau=cd$ 时，
$$
 \boxed{\quad
   \lim_{\tau\downarrow0}
        \frac1\tau\log\frac{\Gamma_{D_c}(d)}{K_X(2d)}
            =2L(d)-\frac{8 P_X(2d,1/2)}{K_X(2d)} .
      \quad}                                                        \tag{2}
$$
$L(d)=-dK_X'(2d)/K_X(2d)$。这里 $P_X$ 为 t16w 的线段双原函数。没有假设菱形是两侧代数的交，没有假设盘模群是几何变换。

## 两个可独立改变的曲率参数

把时空点写成矩阵 $Z=\left(\begin{smallmatrix}u&y\\y&v\end{smallmatrix}\right)$，其行列式是 Lorentz 平方。记
$$
  C=\operatorname{diag}(-c_+,c_-),\quad c_\pm\ge0,\qquad
  F_C(Z)=Z(I+CZ)^{-1},\qquad
  g_w Z=\begin{pmatrix}e^{-w}u&y\\y&e^w v\end{pmatrix}.
$$
$F_C$ 在前管内全纯，逆为 $F_{-C}$。事实上前管条件是 $\Im Z>0$，此时 $F_C(Z)=(Z^{-1}+C)^{-1}$，并有
$$
         \det\Im F_C(Z)=\det(\Im Z)/|\det(I+CZ)|^2 .
$$
对实点 $F_C$ 把 $W$ 映到 $A_C=W_{c_+}^+\cap W_{c_-}^-$，参数零对应整楔。直接计算，$Z$ 在像中时
$$
   -u(1-c_-v)>c_-y^2,\qquad
       v(1+c_+u)>c_+y^2,\qquad u<0<v.
$$
反过来，在这些条件下 $\det(I-CZ)>0$ 且 $F_{-C}(Z)\in W$。这是点几何，未把 $F_C$ 当成网的对称。

对 $f$ 支撑内每个点 $p$，记
$$
     X_p=F_{-C}(p)=
                \begin{pmatrix}-a&y_0\\y_0&b_0\end{pmatrix},
       \qquad a,b_0>0 .
$$
下文仅在此几何计算中用 $a,b_0$ 表坐标。令 $B=K_W$，$U_s=e^{isB}$ 按 $g_s$ 搬运点。对于 $-\pi/2<\Im z\le0$ 令 $w=z+i\pi/2$，置
$$
 \begin{aligned}
   h_{C,p}(w)&=\left(
          \frac{\det(I+C X_p)}{\det(I+C g_w X_p)}
                                   \right)^{1/2},\\
   Z_C(z)&=\int h_{C,p}(w)\,\Psi(F_C(g_w X_p))\,df(p).
 \end{aligned}                                                     \tag{3}
$$
光滑窗时 $df(p)=f(p)d^3p$，根号取实 $w$ 时的正值。分母为
$$
     1+c_+c_-(a b_0+y_0^2)+c_+a e^{-w}+c_- b_0 e^w ,
$$
在闭带内实部为正。$w$ 实时点在 $A_C$ 内，且 $w=0$ 恰为 $p$、标量一。在 $z=s$ 实时，$\Im g_w X_p$ 的行列式为 $a b_0$。由磁二点滑动幂，统一有
$$
        \|Z_C(s)\|^2\le C_f(1+c_+e^{-s}+c_- e^s)^{2\beta-1}.
                                                                    \tag{4}
$$
确实此时分母的模与右边括号可比，$a,b_0$ 在正紧段上，$|h|^2$ 抵消其中一次幂。在内部再乘 $(\cos\Im z)^{-2\beta}$ 就足够。所有这些上盖只需 $c_\pm$ 充分小，以及 $f$ 在固定楔内紧集的支撑和总变差上盖。

## 模反射与平方差

取 $A=A_C$，定义实边两份波及中心为
$$
 \begin{gathered}
        V_C^+(s)=e^{-isK_A}Z_C(s),\qquad
        V_C^-(s)=\mathcal J_A V_C^+(s),\\
        d\gamma(s)=\frac{ds}{2\pi\cosh s},\qquad
        m_C=\int(V_C^++V_C^-)\,d\gamma .
 \end{gathered}
$$
有 $m_C=\Delta_A^{1/4}\xi$，特别 $\Gamma_A(f)=\|m_C\|^2$。对光滑 $f$，在中线 $w$ 实时，$p\mapsto F_C(g_w X_p)$ 是实光滑变元，故所得磁窗也是真实的实内窗。趋向中线可在紧 $w$ 段上作普通向量连续延拓。具体地，在 Fourier 积分中按物理动量 $p'$ 的单位方向对复点的线性相位求 $p$ 梯度。在中线上该梯度模至少为 $c|p'|$，因为实变元可逆且在固定紧集上。邻近中线仍有相同下盖，指数模至多一，用共轭梯度除以梯度模平方分部任意次，得到统一任意次动量快降。于是先对 $K_A$ 作谱截断，在中线反射 $e^{-izK_A}Z_C(z)$，再用条带的 Poisson 积分取中心。由 (4) 去掉谱截断即可，细节同半圆稿。对点窗用小窗逼近，(4) 给共同支配，边界逐点收敛，中心因而有普通范数极限。

置
$$
       B_C^{\rm av}=2\int\|Z_C(s)\|^2\,d\gamma(s),\qquad
       \mathcal D_C=B_C^{\rm av}-\Gamma_A(f)
          =\int\sum_{\pm}\|V_C^\pm(s)-m_C\|^2\,d\gamma(s).            \tag{5}
$$
两份权合为一，故等号精确。$C=0$ 时，$V^+_0(s)=\eta$ 是常向量，$V_0^-(s)=\eta$ 来自楔实性，所以 $B_0^{\rm av}=\Gamma_W(f)$。本页用算术均值，不需要偏心点稿的几何平均取等。

以下把下标 $D,+,-,0$ 依次用于 $(c,c),(c,0),(0,c),(0,0)$。有
$$
        B_D^{\rm av}-B_+^{\rm av}-B_-^{\rm av}+B_0^{\rm av}=o(c),
                   \qquad B_j^{\rm av}-B_0^{\rm av}=O(c)
                         \quad(j=D,+,-).                           \tag{6}
$$
证明时用 $U_{-s}$ 将 (3) 实边推进回零。所得波的范数平方是四个参数
$$
                 c_+,\quad c_-,\quad c_+ e^{-s},\quad c_- e^s
$$
的光滑函数，在这些参数的每个固定非负紧盒上有共同导数上盖，前两个始终足够小。这是因为 $g_{-s}F_C g_s$ 把两个参数分别变成后两个，点在前管内紧集。在 $|s|\le\log(1/c)$，混合差由两次微分受 $C c^2(1+e^s)(1+e^{-s})$ 控制，积分为 $O(c^2(1+|\log c|))$。在正尾用 $t=c e^s\ge1$，$d\gamma/c\le C dt/t^2$。固定 $t$ 时混合差趋零，由 (4) 和 $2\beta-1<1$ 用支配收敛。负尾同理。

为核对 (6) 的第二个上盖，单侧情形在中段的一次展开可能出现 $c\log(1/c)$。此处 (3) 中的点标量必须另作处理。对单侧负端，把 $c_+$ 和 $c_+e^{-s}$ 暂看作独立实参 $c,l$，另一侧为零。若紧窗是单点，则实边范数平方对 $l$ 在零点的一阶导数为零，由行列式的模只依赖 $l^2$ 即见。一般实窗也有这个消去。写推进回零的各磁点为
$$
          p'=\begin{pmatrix} i a&y_0\\y_0&i b_0\end{pmatrix}.
$$
在参数 $l$ 下，$F_{\operatorname{diag}(-l,0)}(p')$ 的两个对角分量在 $l\mapsto-l$ 时变为负共轭，非对角分量变为共轭，标量也变为共轭。该变换由时间反射再作 $x$ 反射的反酉实现。因此全波范数平方在 $l$ 上为偶函数。另一侧同理。于是中段单差至多为 $C(c+c^2 e^{2|s|})$，积分为 $O(c)$，两尾由 (4) 亦然。这给出 (6)。由 $\Gamma_A(f)\ge\Gamma_W(f)$，三份 $\mathcal D_j$ 也都是 $O(c)$。

## 把盘的一端送到固定截锥

令 $h=\log(1/c)$。只看 $s=-h+r$，另一端以时间反射处理。对 $j=D,+$ 分别取
$$
                T_{j,c}=U_h e^{-ihK_{A_j}},\qquad
                n_{j,c}=T_{j,c}m_j .
$$
整体酉 $T_{j,c}$ 保持 (5) 的范数差不变。它把所用模共轭变为推进后区域的模共轭。推进后的几何 $g_h A_j$ 对 $j=+$ 恒为 $W_1^+$，对 $j=D$ 为
$$
                   W_1^+\cap W_{c^2}^-\ \uparrow\ W_1^+ .
$$
每个支撑紧包含于 $W_1^+$ 内部的局域测试最终都在这列区域内。故真空图投影强收敛，模酉在固定参数及模共轭亦强收敛。可用图投影第一块 $(1+\Delta)^{-1}$ 的强收敛，先在 $(0,1)$ 的紧内段作连续谱演算，再用极限无两端原子放开截断。模共轭同理用第二行第一块及内段上非零的 $\sqrt{\Delta}/(1+\Delta)$。仅需固定参数的强收敛。

对于固定实 $r$，$T_{j,c}V_j^\pm(-h+r)$ 在两种 $j$ 下有相同强极限 $V_\infty^\pm(r)$。确实正侧是
$$
         e^{-ir K_{g_h A_j}} U_h Z_j(-h+r).
$$
在点和标量中，$X_p\to p$，$g_h F_C g_{-h}$ 对应参数 $(1,0)$ 或 $(1,c^2)$，实边点都在固定前管内紧集。因此 $U_h Z_j(-h+r)$ 在两种情形有同一极限。负侧用模共轭即可。

对 $j=+$，记 $V_c=e^{icQ}$。由偏心点稿 (3) 得
$$
              m_+=V_c e^{cQ}\eta,\qquad
              n_{+,c}=V_1 e^{cQ}\eta\ \longrightarrow\ V_1\eta .
                                                                    \tag{7}
$$
令 $n_\infty=V_1\eta$。当 $r\ge0$，
$$
       \|T_{+,c} V_+^\pm(-h+r)-n_{+,c}\|
                       \le C_f(e^{-r}+c).                          \tag{8}
$$
具体地，正侧是
$$
        V_1 e^{-i e^{-r}Q} U_{-r} U_h Z_+(-h+r).
$$
末两次推进送回零的波与 $\eta$ 相差至多 $C_f(e^{-r}+c)$，用 (6) 证明中前管内紧集上的光滑性。因为 $\eta\in\operatorname{Dom} e^{c_0 Q}$ 对某固定 $c_0>0$ 成立，作用于 $\eta$ 的两份指数误差也有此界。负侧由变换后的模共轭固定 $n_{+,c}$ 得出。

令 $\mathcal I$ 为
$$
       \mathcal I=\int_{\mathbb R}\frac{e^r}{\pi}
                         \sum_{\pm}\|V_\infty^\pm(r)-n_\infty\|^2\,dr .
$$
则
$$
                 \lim_{c\downarrow0} \mathcal D_+/c=\mathcal I .
                                                                    \tag{9}
$$
因为 $d\gamma(-h+r)/c=e^r\,dr/(\pi(1+c^2 e^{2r}))$。负 $r$ 尾由 (4) 的 $C e^{(1-2\beta)r}$ 平方上盖处理。正 $r$ 尾用 (8)，其中 $e^{-2r}$ 在 $r>L$ 只付 $O(e^{-L})$，常数 $c^2$ 用整份权积分得到 $O(c)$。固定紧段则直接取极限。

## 中心的确定及相加

对推进后的盘中心 $n_{D,c}$ 也有
$$
                              n_{D,c}\longrightarrow n_\infty .     \tag{10}
$$
不需要在大参数 $h$ 下比较两个区域的模酉。固定 $L>1$，在 $L\le r\le L+1$ 上 $d\gamma(-h+r)/c$ 的密度对小 $c$ 至少为 $c_*e^L$。由 (6) 后的 $\mathcal D_D/c\le C$，得
$$
     \int_L^{L+1}
          \|n_{D,c}-T_{D,c}V_D^+(-h+r)\|^2dr\le C e^{-L}.
$$
第二向量在固定区间上按平方积分收敛于 $V_\infty^+(r)$，由 (8) 其极限与 $n_\infty$ 相差至多 $C e^{-L}$。取上极限再令 $L\to\infty$ 即得 (10)。

现在在盘的方差式 (5) 中只保留 $s=-h+r,\ |r|\le L$。除以 $c$ 后由 (10) 和前述收敛得到 (9) 右边在该段的积分。另取 $s=h+r,\ |r|\le L$，由时间反射把 $f$ 改成 $\mathsf T f$，用完全相同的证明得到另一侧的对应积分。确实反射在点矩阵上互换并取负两个对角元，横坐标不变，同时把实参数 $s$ 送到 $-s$，(3) 的标量取共轭。两段最终不交，故 $L\to\infty$ 得
$$
        \liminf_{c\downarrow0}
          \frac{\mathcal D_D-\mathcal D_+-\mathcal D_-}{c}\ge0 .
$$
与 (6) 合用，这给 (1) 第一行右侧作为上盖。

相反方向对实光滑窗已由两侧下盖稿 (3)–(8) 得到。点窗和有限实组合按该稿末节，用稍大的固定 $c_0$ 及本稿 (3)–(5) 的点极限控制两侧图差除 $\sqrt c$ 后的逼近误差。因而 (1) 第一行成立。第二行用 (7) 与时间反射。最后代入偏心点稿 (4) 即得 (2)。

此处只证明真实盘的一阶，不把两份截锥的二阶项也直接相加。未得盘的几何平均上盖在一阶必须取等。
