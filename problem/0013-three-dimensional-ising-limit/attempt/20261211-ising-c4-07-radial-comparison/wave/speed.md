# 消去换轴相位后的导数范数

采用[全向量式 (1)–(2)](../global/vector.md)、[调和内积 (1)–(4)](gram.md)与 [06 三变量稿 (1)–(2)](../../20261211-c4-06-exterior-response/scalar/triple.md)的候选输入。这里仍取伸缩不变概率。记 $A=\pi D/4$，$D$ 是一个真实剪切偏振的质量谱常数。按 [06 的方差 (1)–(2)](../../20261211-c4-06-exterior-response/scalar/variance.md)，令
$$
 \begin{gathered}
 N_p=\nu(p)Z,\qquad U_p=\mathscr R(p)N_p,\qquad
 B=\langle Z,N_1\rangle,\qquad V=\|M N_1\|^2,\qquad
 F_* = F(1,0,-1),\\
      B\le V\le 2B,\qquad \|N_1\|^2=2B-V .
 \end{gathered}
$$
$F$ 为三变量稿的全对称余项。$U_p$ 在本页是单一内部向量。这里无需对 $N_p$ 直接按范数求导。

## 结论

$p\ne0$ 时 $U_p$ 在质量型域局部实解析，且
$$
 \boxed{\quad
     \|(1+M^2)^{1/2} U'_1\|^2=24F_*+V,\qquad
        B>0\ \Longrightarrow\
             48F_*> B+2V\ge3B .
 \quad}                                                             \tag{1}
$$
因此 $F_*\le B/16$ 是使 $B=0$ 的充分条件。它尚未从上述输入证明。与 [06 余项上盖 (2)](../../20261211-c4-06-exterior-response/scalar/residue.md) 合用得 $B+2V<9A$ 于 $B>0$。

还有一个给两种符号的完整内积式。对 $\epsilon=\pm1$，$s\in\mathbb R$ 令 $p=e^{s/2}, r=\epsilon e^{-s/2}$，并置
$$
 \begin{aligned}
     P_\epsilon(s)&=2(p-r)^2 F(p,0,-r),\\
     C_{\epsilon,0}(s)&=\langle U_p,U_r\rangle,\qquad
     C_{\epsilon,1}(s)=\langle M U_p,M U_r\rangle .
 \end{aligned}
$$
它们为实偶函数。则
$$
 \boxed{\quad
 C_{\epsilon,1}(s)+\cosh s\,C_{\epsilon,0}(s)
   =B\big(\cosh(3s/2)+\cosh(s/2)\big)
     -\left(\tfrac12\partial_s^2-\tfrac18\right)
                       \big(\sinh^2s\, P_\epsilon(s)\big).
 \quad}                                                             \tag{2}
$$
对 $j=0,1$，$C_{+,j}\pm C_{-,j}$ 都是实轴上的正半定核。特别地，取两符号之差，在 (2) 的右边只剩同一微分算子作用于
$\sinh^2s\,(P_--P_+)$，其中 $P_--P_+$ 也正半定，见 [06 余项的单边上盖 (5)](../../20261211-c4-06-exterior-response/scalar/residue.md#一个单边上盖)。除以 $\cosh s$ 后右端仍应正半定，因为 $\operatorname{sech}s$ 的 Fourier 变换是 $\pi\operatorname{sech}(\pi\xi/2)$，例如用平移 $i\pi$ 的留数积分。

## 换轴后的有理项

依[调和内积 (4)](gram.md#剩下的是转动)，
$$
          U_p=Y_p+R_p,\qquad
             Y_p=\tfrac{p^2}2\kappa Z_p,\qquad
           [R_p]_\pm=D\,\frac{p^3}{(p\pm iM)^3}.
$$
确实 $R_p=\mathscr R(p)V_p$，$V_p=p^2 v_p/(p^2+M^2)$，换轴先反射、后乘自旋二相位即可。因而
$$
 \begin{aligned}
       R_p &=v_p-pv'_p+\tfrac12 p^2 v''_p
              = Z-Z_p+p Z'_p-\tfrac12 p^2 Z''_p ,\\
   (M^2+p^2)R_p &=p^2(v_p-2p v'_p)=p^2(Z-Z_p+2p Z'_p).
 \end{aligned}                                                       \tag{3}
$$
$Z$ 写法在正长度带解读，前后两式中的 $v_p$ 写法是通常质量向量。$R_p$ 在 $\operatorname{Dom}M^2$ 图中局部实解析。

$\kappa Z_p$ 在 $\operatorname{Dom}M$ 图中的局部实解析性可如下取得。在不穿虚轴的小复盘中，以 $z$ 代替 $p$，$|p|$ 换为 $\operatorname{sgn}(p)z$，并要求 $\Re(z^2)>0$。在[02 的长度式 (3)](../../20261211-ising-c4-02-entropy/contact.md)用参考长度的指数尾，得到 $\Lambda Z_z,\kappa Z_z$ 的局部二次范数上盖和全纯性。按 [02 曲率稿 (2) 的复调和估计](../../20261211-ising-c4-02-entropy/loss/curvature.md#单个复参数的能量界)，对固定有界实光滑 $g$，$g(0)=0$，
$$
       \|M G(g)Z_z\|^2+\Re(z^2)\|G(g)Z_z\|^2
                =\langle Z_z,(G(g'^2)-G(g')^2)Z_z\rangle .
$$
取 $g(x)=x^2/(1+x^2/L^2)$，$|g'|\le 2|x|$，右侧至多 $4\|\Lambda Z_z\|^2$。$L\to\infty$ 用普通二次收敛和闭图下半连续，得质量图的局部上盖。质量谱截断后配对，再用局部有界性，即有质量图全纯性。在实轴还可将任意两份这样的截断之差用同一等式及支配收敛处理，得强图收敛。

## 两个任意动量的能量

暂取任意实 $p,r\ne0$。对含 $\kappa$ 的量使用
$$
    K(p,r)=\langle\Lambda Z_p,\Lambda Z_r\rangle,\qquad
    K(p,0)=\langle \kappa Z_p,Z\rangle=\frac{2B}{|p|} .
$$
轴上的配对由 [02 和式 (1)](../../20261211-ising-c4-02-entropy/sum.md) 和伸缩得到。按 [08 四动量的调和源处理](../../20261211-ising-c4-08-even-spectrum/four.md#两种极化)，相同实剖面两端的双对易子给
$$
     \langle M Y_p,M Y_r\rangle+
             \tfrac{p^2+r^2}{2}\langle Y_p,Y_r\rangle=p^2r^2K(p,r).
                                                                    \tag{4}
$$
这里先用 (3) 下方的有界截断，两端取同一调和近似尺度 $\delta$。源的误差为 $O_{p,r,L}(\delta)$，因短长度处两个乘子的积为 $O_L(\Lambda^4)$。源去掉后送 $L\to\infty$，左侧由图收敛，右侧按 $\mu$ 的零质心与 $4\kappa$ 的上盖传递。除以 $p^2 r^2/4$ 后，右侧正是 $4K$。

为简化常数，用 [06 的剪切参照](../../20261211-c4-06-exterior-response/scalar/triple.md#只含剪切的参照) 作代数相减。它的 $\kappa^0=\lambda^2$，相应 $Z_r^0$ 每列是 $|r|e^{-|r|\lambda}$ 或 $r e^{-|r|\lambda}$ 乘固定列。由直接微分，
$$
      R_r^0=-\tfrac{r^2}2\lambda^2 Z_r^0,\qquad U_r^0=0.
$$
该参照也有 (4)，可直接将质量型的径向导数平方用于 $\lambda^2 Z_r^0$，按乘法法则分部积分。余弦、正弦两种端点因 $\lambda^2$ 而不留边界项。不要求参照整体满足速度饱和。因 $M^2$ 与 $J_t,J_w$ 交织，纯 $R$ 的所有内积在两种模型相同。

下面的差记为
$$
 k(p,r)=K(p,r)-K^0(p,r)
             =2(p-r)^2 F(p,0,-r),\qquad k(p,0)=2B/|p|.
$$
令 $h(p,r)$ 是 $\langle\kappa Z_p,R_r\rangle$ 的两模型之差。由 (3) 得
$$
     h(p,r)=k(p,0)-k(p,r)+r k_r(p,r)
                          -\tfrac12 r^2 k_{rr}(p,r),
$$
以 $k_r,k_{rr}$ 表有号的第二变量导数。同理 $\langle\kappa Z_p,(M^2+r^2)R_r\rangle$ 的差为 $r^2(k(p,0)-k(p,r)+2r k_r(p,r))$。这些微分只用带一次长度的解析性。因 $k$ 为 $-1$ 次齐次，$p k_p+r k_r=-k$，将 (4) 与两个交叉相加，得到
$$
 \begin{split}
 \mathcal E(p,r)&=\langle M U_p,M U_r\rangle+
                  \tfrac{p^2+r^2}{2}\langle U_p,U_r\rangle\\
 &=B p^2r^2\big(|p|^{-1}+|r|^{-1}\big)-p^2r^2 k(p,r)
       +\tfrac14(p^2-r^2)
                    \big(p^2 h(p,r)-r^2 h(r,p)\big).                \tag{5}
 \end{split}
$$
这里 $k(r,p)=k(p,r)$ 来自反射和实结构。

取 (2) 的参数。$r\partial_r$ 作用于 $k$ 等于 $-\tfrac12-\partial_s$，$p\partial_p$ 对应 $-\tfrac12+\partial_s$。因此
$$
    h(p,r)=2B/|p|+
        \left(-\tfrac{15}{8}-2\partial_s-\tfrac12\partial_s^2\right)P_\epsilon(s).
$$
$h(r,p)$ 换 $p,r$ 及导数符号。代回 (5)，得 (2)。$U_p$ 的伸缩为 $U_p=\sqrt{|p|}\,\mathcal U_{1/|p|} U_{\operatorname{sgn}p}$，其中 $\mathcal U$ 是内部长度伸缩酉。$M U_p$ 同样有次数 $3/2$ 的伸缩。故 $C_{\epsilon,j}$ 是两向量间的酉平移配对，同时翻号为横反射，其和差就是相应两份正核。

## 对角求导

对 $p,r>0$，$\mathcal E(p,r)=(pr)^{3/2} E(\log(p/r))$，其中 $E$ 为 (2) 的右端取 $\epsilon=+1$。当 $s\to0$，
$$
   E(s)=2B+\left(\tfrac54 B-12F_*\right)s^2+o(s^2).
$$
事实上 $P_+(s)=2s^2 F_*+o(s^2)$，因它实解析，对 $\sinh^2s\,P_+(s)$ 取两次导数时四次首项给 $24s^2 F_*$。于是
$$
          \partial_p\partial_r\mathcal E(1,1)
              =\tfrac94 E(0)-E''(0)=2B+24F_* .
$$
左端也为
$\|(1+M^2)^{1/2}U'_1\|^2+2\Re\langle U_1,U'_1\rangle$。
末项为 $2B-V$，即得 (1) 首式。又
$$
     2\Re\langle U_1,U'_1\rangle=2B-V,\qquad
     2\Re\langle M U_1,M U'_1\rangle=3V .
$$
对两个内积各用 Cauchy，得
$\|(1+M^2)^{1/2}U'_1\|^2\ge (2B-V)/4+9V/4$。
$B>0$ 时 $U_1,MU_1$ 均不为零。等号将要求同时有 $U'_1=U_1/2$ 和 $M U'_1=3M U_1/2$，不相容。由此得严格下界。
