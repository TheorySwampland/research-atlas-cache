# 调和边界波的转动型

本端 ising-c4-06。沿用[异号位置稿](opposite.md)、[07 调和波双对易式 (1)](../../20261211-ising-c4-07-radial-comparison/wave/transfer.md)的输入。仅在伸缩不变概率的增广网使用完整的转动型。$J_*=jM$ 的方向与物理转动 $J$ 一致，按[有号一次矩](first.md#固定符号)确认。以下写 $J$。$P_{\le0},P_{\ge0}$ 表相应半轴静止自旋投影。所有上游保留候选状态。

## 结论

写 $\zeta(dx)=\langle Z,\mu(dx) Z\rangle=(B/\pi) dx/x^2$ 于 $\mathbb R^\times$，$B=\langle Z,\nu(1)Z\rangle$，见 [02 角尾 (2)](../../20261211-ising-c4-02-entropy/spin.md)。对每个 $g\in C_c^\infty(\mathbb R^\times)$，令 $Tg=G(g)Z$，先截正长度带，按范数收敛。则
$$
 \boxed{\quad
     G(g)Z_r\longrightarrow Tg\quad (r\to0)
            \quad\text{在 }\operatorname{Dom}M\cap
                      \operatorname{Dom}|J|^{1/2}\text{ 的图范数中}.
       \quad}                                                       \tag{1}
$$
对复测试用第一槽反线性的约定，
$$
 \begin{aligned}
    \|Tg\|^2&\le\int |g|^2d\zeta,\\
    \langle MTf,MTg\rangle
        &=\int\overline{f'}g'\,d\zeta-\langle Tf',Tg'\rangle,\\
  2\langle Tf,J Tg\rangle
        &=\int(x\overline{f'}g'-(\bar f g)')d\zeta+
                    \langle Tf',Tg\rangle+\langle Tf,Tg'\rangle .    \tag{2}
 \end{aligned}
$$
最后一行为半阶配对。谱测度 $\mu$ 的输出不需在 $J$ 算子域中。这里 $Z$ 自身通常不是向量。

## 补回两个方向

先把[异号位置 (1)–(2)](opposite.md)于 $x>0$ 的投影扩至 $P_{\le0}$。无真实接触的 $j=0$ 行使用相同公式，指数零，输出 $|J|^{1/2}$ 也零。在 $j=-2$ 上只需另加真实应力一项。按 [07 完整向量式 (2)](../../20261211-ising-c4-07-radial-comparison/global/vector.md)，其负行读数除以 $D$ 为
$$
                 -\frac{M^3}{(r-2iM)^2}\,e^{-Mx}.                   \tag{3}
$$
确实 $G(g)=-\int\varphi(q)\nu(q)dq$，接触项被积函数除去 $-\varphi(q)$ 为
$$
   \frac{-iM(q+r)q^2}{(q+r-iM)^2(q+iM)(r-iM)} .
$$
下半平面只有 $q=-iM$ 的极点，留数 $i M^3/(r-2iM)^2$，顺时针方向与外面负号给 (3)。先在正紧质量带计算，然后恢复为两标签子空间中唯一仅有负行的向量。由 $M^3/(r^2+4M^2)\le C M^3/(|r|+M)^2$ 直接在二幂带积分，(3) 满足异号位置稿的三条上盖。负位置及非负自旋用反射。

## 取强极限

对异号位置稿中的单个平滑质量环窗 $u$，当 $r\to0$ 时 $H_r u\to H_0u$ 在 $M$ 的图范数中成立。确实实虚部剖面之差 $f_{r}-f_s$ 所对应的 $G$ 在固定 $\kappa$ 谱上趋零，绝对值至多 $C\kappa$。速度型的上盖是两份空间导数先减原点值再作差的均方，在固定标量概率上趋零且至多 $C\kappa$。因此用[异号位置稿 (4)–(5)](opposite.md)的两项能量式及支配收敛得图 Cauchy 性。固定 $m$ 上 $C_r(m)$ 强连续，在前述带 $\sqrt{|J|}$ 的一致上盖下也是如此。用该稿的分离级数逐项传递，再按环求和，得到异号部分 $\|\,\cdot\,\|+\|M\,\cdot\,\|+\||J|^{1/2}\,\cdot\,\|$ 中的强收敛。真实接触 (3) 亦由同一上盖传递。特别地有
$$
     \||J|^{1/2}P_{\le0}\mu(dx)Z\|/dx\le C x^{-2}\quad(x>0)          \tag{4}
$$
按向量密度意义读。

普通范数下 $G(g)(Z_r-Z)=-G(g)v_r$ 趋零。$M$ 图范数的证明取 02 的共同短长度近似。对实 $g$，$u=Z_r-Z$，有
$$
   \|MG(g)u\|^2=\langle u,\Gamma_g u\rangle
                    -r^2\Re\langle G(g)u,G(g)Z_r\rangle .
$$
这和[能量稿 (3)](energy.md)相同，只是基准参数为零。右边趋零，因为 $\Gamma_g$ 有界，$\|v_r\|\to0$。复窗拆开。

剩下同号自旋的半阶范数。先取实 $g$ 支在正半轴，令 $r,s\ne0$。由 [07 调和波转动 (1)](../../20261211-ising-c4-07-radial-comparison/wave/transfer.md) 对两端各取一次差，得
$$
      \langle G(g)(Z_r-Z_s), J G(g)(Z_r-Z_s)\rangle\longrightarrow0
                                                  \quad(r,s\to0).
$$
确实含 $\mathcal B(g,g)$ 的项有界算子乘上两份 $v_s-v_r$，余项只花 $C|r-s|\|G(g)Z_r\|\|G(g)Z_s\|$。已知负半轴的半阶图差趋零，故正半轴同样。反射、分片和复线性给 (1)。

## 读出型

第一行由条件 Cauchy，第二行由[07 调和配对](../../20261211-ising-c4-07-radial-comparison/wave/gram.md)给出。第三行由 (1) 传递 07 的双对易式。对实窗，楔实结构保持 $Z,\mu$ 及 $J$，故两实向量之间的 $J$ 型实对称。于是先用实极化，再复化两槽即可。取 $r=0$ 后无原点代价，因所有剖面与其空间导数均支在离零紧集。

**边界。** (4) 只在异号半轴给可积密度。(1) 尚不允许用不衰减的 $g=1-e^{ipx}$ 替代紧窗。对在无穷处振荡的实窗，(2) 第三行中的 $x|g'|^2 d\zeta$ 在单侧就有对数费用。
