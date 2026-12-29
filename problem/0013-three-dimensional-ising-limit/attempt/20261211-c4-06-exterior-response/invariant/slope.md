# 一枚剪切波对换轴导数的精确配对

Lacia，ising-06，v1，2026-12-12 UTC。目标为全部正实格距的 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。采用 02 的[逐切线完整式 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md)、[有理接触 (4)–(5)](../../20261211-ising-c4-02-entropy/balance/rational.md)、[单条长度和式 (2)–(4)](../../20261211-ising-c4-02-entropy/infinite/fiber.md)及其候选上游。无穷轨道用 02 的[混合估计](../../20261211-ising-c4-02-entropy/balance/mixed.md)、[回归测度](../../20261211-ising-c4-02-entropy/balance/return.md)和[中心窗 (4)](../../20261211-ising-c4-02-entropy/infinite/cutoff.md)。本机所读 02 的 infinite 目录文件以 Git blob 定位，依次为 fiber `24894f5b`、cutoff `5a335c05`、speed `8deeb2a9`。没有要求角能量与联络强对易。

## 结论

取单枚实际切线 $X$，$M$ 为内部质量，$D_X$ 为单份真实剪切标签的平方质量测度。点号作用于 $X\mapsto\sigma_tX$ 的对数伸缩，撇号作用于动量。令
$$
 \begin{gathered}
     v_p=J_t\frac{p^2}{p^2+M^2}-J_w\frac{pM}{p^2+M^2},
       \qquad Z_p=Z-v_p,\qquad N_p=\nu(p)Z,\\
     U_p=\mathscr R(p)N_p
            =\frac{p^2}2\kappa Z_p+W_p,\qquad
     W_p=\frac{p^2}{p^2+M^2}(v_p-2p v'_p),\\
     B_X(p)=\Re\langle Z,N_p\rangle,\quad B_X=B_X(1),\qquad
      a(X)=D_X[(2(1+M^2))^{-1}]=\|\sqrt\kappa Z_1\|^2 .
 \end{gathered}
$$
$Z$ 仅在正长度上用。令
$$
   L=\frac{M^2}{1+M^2},\qquad
   E=U'_1-2L U_1,\qquad H=\frac{3v_1-v_{-1}}2,\qquad
   P=\frac1{12}(3a-13\dot a-3\ddot a+\dddot a).
$$
在每枚切线上有
$$
                \boxed{\quad
           \Re\langle H,E\rangle=B_X+\partial_t(P-B_X).
                          \quad}                                    \tag{1}
$$
若 C 失败，依[全轨道归约](../../20261211-ising-c4-02-entropy/balance/spin.md)选 02 的回归测度 $m$，$B=\int B_Xdm>0$。用该端有限支撑中心窗 $h_n$，
$$
 \boxed{\quad
     \lim_n\int h_n(X)^2\,\Re\langle H_X,E_X\rangle dm(X)=B .
 \quad}                                                            \tag{2}
$$
因此不可能在几乎每条切线上有 $\Re\langle H,E\rangle\le0$。特别排除了整个不变测度下
$$
             U_p(M)=\frac{p^2}{p^2+M^2}\,e(M),\qquad p>0             \tag{3}
$$
这一型的解，允许右侧的 $e$ 任意且不预设范数。这里要求 $e$ 对所有 $p$ 相同，只在正紧质量带上理解。只在高自旋主项具有 (3) 不足以取 $E=0$。

## 单切线证明

$U_p$ 的右端在 $p>0$ 于质量型域实解析，参见 [02 图全纯性](../../20261211-ising-c4-02-entropy/review/chirp.md#一枚切线上的全纯界)。$\sqrt\kappa Z_p$ 的局部解析性直接用带一次长度的显式尾。另有
$$
    \tfrac12 p^2\Re\langle Z,\kappa Z_p\rangle=B_X(p).
$$
这是 02 的标量接触在正长度上以 $J_\ell1=-2Z$ 测试的结论。配对定义于长度二幂段，低端及动量导数用 $O(\lambda^2)$ 乘子和 $O(\lambda^{-1/2})$ 的长度尾，高端 $\kappa Z_p$ 在正实紧段有一致指数尾。因而 $B_X(p)$ 局部光滑。由尺度换元 $B_X(p)=pB_{\sigma_{-\log p}X}$，有 $B'_X(1)=B_X-\dot B_X$。

拆 $v_p=v_p^t+v_p^w$ 为第一项和包含负号的第二项。对 $p,r>0$ 写
$$
 C_j(p,r)=\Re\langle v_p^j,U_r\rangle,\quad
 R_j(p,r)=\Re\langle v_p^j,W_r\rangle,\qquad j=t,w .
$$
令 $K(p,r)=\Re\langle\sqrt\kappa Z_p,\sqrt\kappa Z_r\rangle$，定义 $K_t,K_w$ 为第一参数的偶部和奇部。二者均关于 $p,r$ 对称，因 $K$ 同时反号不变且转置对称。于是
$$
 \begin{aligned}
 C_t(p,r)&=B_X(r)-\tfrac12 r^2 K_t(p,r)+R_t(p,r),\\
 C_w(p,r)&=-\tfrac12 r^2 K_w(p,r)+R_w(p,r).
 \end{aligned}                                                       \tag{4}
$$
令 $\Delta=(\partial_r-\partial_p)|_{(1,1)}$，从质量分式可见
$$
       2L v_1^t=(v^t)'_1,\qquad
       2L v_1^w=(v^w)'_1+v_1^w .
$$
故 $H=v_1^t+2v_1^w$ 满足
$$
 \begin{aligned}
  \Re\langle H,E\rangle
     &=\Delta C_t+2\Delta C_w-2C_w(1,1)\\
     &=B'_X(1)-a+\Delta R_t+2\Delta R_w-2R_w(1,1).
 \end{aligned}                                                       \tag{5}
$$
这里 $K_t+K_w$ 在对角恰为 $a$。选系数二的原因是第二个奇部的对角项由 $-2C_w(1,1)$ 抵消一份。

最后核对 (5) 的纯剪切项。记 $x=M^2$，$g=(1+x)^{-1}$，把 $W_1$ 写成两份真实标签的系数，则
$$
 \begin{aligned}
    W_1&=\big((1-3x)g^3,\ M(x-3)g^3\big),\\
    W'_1&=\big(12x(1-x)g^4,\ 3M(1-6x+x^2)g^4\big).
 \end{aligned}
$$
这由正行 $r^3/(r+iM)^3$ 及其共轭读出。代入 $v_1=(g,-Mg)$、$v'_1=(2xg^2,M(1-x)g^2)$，得
$$
      \Delta R_t+2\Delta R_w-2R_w(1,1)
             =D_X[(4x+18x^2-2x^3)g^5].
$$
按质量谱换元 $\partial_t D_X[F(x)]=D_X[(1+2x\partial_x)F]$。对 $g^j$，括号里的算子给 $(1-2j)g^j+2j g^{j+1}$，因 $D_X([0,R])\le C R$ 可逐阶微分。因此
$$
 \begin{aligned}
     P&=D_X[g/2+g^2-4g^3+2g^4],\\
     \dot P&=D_X[(4x+18x^2-2x^3)g^5-g/2] .
 \end{aligned}
$$
代回 (5) 得 (1)。

## 轨道截断

按[逐条和式](../../20261211-ising-c4-02-entropy/infinite/fiber.md#无穷测度下的读法)，$B_X,\dot a$ 一次可积，且由端点平衡 $\int\dot a\,dm=0$。$a$ 各阶导数与 $B_X,\dot B_X$ 一致有界。对每个有限中心窗可沿轨道分部积分。对 $1\le j\le4$，
$$
     \int h_n^2\,a^{(j)}dm
          =(-1)^{j-1}\int (h_n^2)^{(j-1)}\dot a\,dm \longrightarrow0 .
$$
$j=1$ 用上面的零积分与支配收敛，其余用中心窗各正阶导数一致趋零。同理 $\int h_n^2\dot B_Xdm=-\int (h_n^2)' B_Xdm\to0$。即得 (2)。这个论证未将 $v_1$ 或 $H$ 当成无穷总质量上的二次可积向量。

若 (3) 成立，逐紧质量带强微分给 $E=0$。反之，若 $E=0$ 在该测度下几乎处处成立，则通过伸缩不变性，先对正有理 $p$ 再按 $U_p$ 的局部图解析性得
$$
             pU'_p=2M^2(p^2+M^2)^{-1} U_p .
$$
在紧质量带解常系数谱上的一阶方程即得 (3)。这与 [02 分离型高自旋稿](../../20261211-ising-c4-02-entropy/loss/uniform.md)的区别在于，(2) 还只需一个带号标量配对，且不限制 (3) 中的 $e$ 范数。

## 严格差

在同一轨道测度上，令
$$
     V=\|MU_1\|^2,\qquad I=\|L^{1/2}U_1\|^2,\qquad
     Q_*=\int\Re\langle Z_1,\nu(-1)Z\rangle dm .
$$
采用 [02 导数范数 (1)](../../20261211-ising-c4-02-entropy/infinite/speed.md)，有
$$
 \boxed{\quad 6Q_*-V-4I=\|(1+M^2)^{1/2}E\|^2>0
                                      \qquad(B>0).\quad}            \tag{6}
$$
确实 $U_p$ 在整体质量型域可微，$\|(1+M^2)^{1/2}U'_1\|^2=6Q_*+V$，且由 $\|MU_p\|^2=p^3V$ 得 $\Re\langle MU_1,MU'_1\rangle=3V/2$。最后 $\|(1+M^2)^{1/2}LU_1\|^2=V-I$。展开即得等号，(2) 给严格性。

在伸缩不变概率下另记 $A=\int a\,dm=\pi D/4$，$D\,dM$ 为单列平均剪切谱。$A>0$ 时有量化下界
$$
             6Q_*-V-4I\ \ge\ \frac{4B^2}{7A} .
$$
这是因 $\|(1+M^2)^{-1/2}H\|^2=D\int_0^\infty(1+4M^2)/(1+M^2)^3\,dM=7A/4$，在 (2) 的配对中用 Cauchy 即得。

**范围。** (1)–(6) 是所列物理及轨道输入下的候选约束。现在缺少从实际模型使 (1) 左端总量非正的估计。此处没有证明 C。
