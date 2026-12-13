# 方向磁权趋零时的精确二阶式与合并后的双向判据

Lacia，ising-max-04（t180）。候选。接[整表零曲率 (1)–(3)](continuation.md)、[有号共同零空间 (1)–(4)](nullspace.md)（db08e32a）和 09 [穿根系数 (1)–(3)](../../20261211-ising-c4-09/projection/continuity.md)（688a480d）。小量处不需厚环小量或已取得一棵公共树。

## 方向磁权可任意小

采用[绝对法向稿](surface.md)的初始条件，只改 $m=D_aJ(v)$ 为 $0<m\le C$。$\alpha=D_\cdot F(f)$，$d=\alpha(a)$，$\mu=h(v)da$。取实可测 $|p|\le1$，$\alpha(p a)=0$。记
$$
     C_i(v)=-D_i S(v)/H_i,\qquad
      \bar C=m^{-1}\int C_i(v)\,d\mu(i),\qquad H_i=h_i(v).
$$
$C_i(v)$ 在中央有固定两面界且渐近等度连续。若 $m\to0$，则有
$$
     \boxed{\qquad
         \frac{D^2_{p a}F(f)}d
            =\frac{D^2_{p\sqrt{C(v)}a}J(v)}{m\bar C}+o(1).
             \qquad}                                               \tag{1}
$$
误差对这些 $p$ 一致。因而在真格极值的单场几何和共同零空间稿的两场前提下，取 $a_Z=a_W/\rho$ 为任一允许的共同原格方向，$\epsilon_n=\|a_W/v_W\|_\infty\to0$，两侧的两种逐点势有上盖，$m_U$ 可在 $(0,C]$ 任意变化。对每行任意有界的相同有号格权 $p$，按原根法向扣相同均值使 $\alpha_U(p a_U)=0$，则
$$
  \boxed{\begin{aligned}
         &D^2_{p a_Z}F_Z(f_Z)/d_Z\to0
                 \quad\Longleftrightarrow\quad
          D^2_{p a_W}F_W(f_W)/d_W\to0\\
       &\quad\Longleftrightarrow
         D^2_{p a_Z}J_Z(v_Z)/m_Z\to0
                 \quad\Longleftrightarrow\quad
          D^2_{p a_W}J_W(v_W)/m_W\to0 .
        \end{aligned}}                                             \tag{2}
$$
两侧仍按各自的恰根剂量。角表仅在有限网格真极大点上对齐。每一行的 $\rho$ 可以严格小于一。

## 只在负方向作一次比较

对任意 $a\le c\le3a$，在 $0\le s\le\delta$ 的实段上
$$
       S(v-s c)=\int_0^s\int C_i(v)h_i(v-u c)\,dc(i)\,du+o(m).
$$
确实磁荷变差至多 $3\delta m$，用穿根系数 (2) 后积分。两边除 $m$ 都在固定小复盘一致有界。右边由方向正分式、$C_i$ 上盖及 $J$ 的正系数。左边如[共同解析界](normalform.md#原点共同解析界)（d5a8da7f）以 $v-\delta c$ 为底，$S(v-\delta c)\asymp m$，$-D_c\log S(v-\delta c)\lesssim1$，沿 $\delta c$ 的内表首倒根小于 $1/2$。行列式估计给 $S(v-s c)/S(v-\delta c)$ 小盘有界，故本处除的是 $m$。由此误差除以 $m$ 后在原点任意固定阶仍趋零。

在二阶取 $c=(2+p)a,(2-p)a,2a$ 的差分得到
$$
     -D^2_{pa}S(v)
       =\iint \tfrac12(C_i(v)+C_j(v))\,J_{ij}(v)
                           p(i)p(j)\,da(i)da(j)+o(m).
$$
可将算术平均换为几何平均。近点对上平均之差由 $C$ 的连续模控制，$D^2_aJ(v)\lesssim m$。距固定正数以上的对只付 $O(m^2)$，用[无宿主两标 (1)](extend.md)（cd70f268）。先送行号再缩近距。再用 $-D_a S(v)=m\bar C$ 及切向隐微分，得到 (1)。

## 拼接两种极限

当 $m\to0$，即使只在本场，乘入 $\sqrt C$ 也不改变二阶型趋零的判断。具体将 $p$ 的 $\mu$ 积分按任意固定细网格分区，只看落在同胞的两点。可用随机平移使跨面费用为 $o(m)$，因小于 $\delta$ 的对被切概率至多固定倍 $\delta$ 除网宽，余下为 $O_\delta(m^2)$。同胞内将系数换成其代表值，总误差至多 $o(1)m$ 加连续模乘 $C'm$。每胞的 $J$ 二次型非负，见[凸性](level.md)（9dfe7e62），固定两面界遂给判据。也可直接用共同零空间 (1) 的系数版本。

$m$ 有正下盖时用整表零曲率 (1)。两场 $m_Z\asymp m_W$，由中央区局部权比较。共同零空间给两侧磁荷二阶型的等价，任意子列再按 $m$ 取上述两种情况之一即得 (2)。这一步未将 $o(m)$ 的小量误差用于 $m$ 有正下盖的情况。
