# 已变温时再用原临界磁窗改温

取有界紧支实空间剖面 $b,c$。用[截断 (1)–(4)](cutoff.md)中的**同一份**原临界磁乘法 $V_\rho(c)$，$H_b$ 用[温度演化 (1)](evolution.md)。加上[非齐次偶混合](even.md)、[局部替换](replace.md)、[两段比较](junction.md)和[格层传递](transfer.md)的输入。记
$$
    L_\rho=H_b-V_\rho(c),\qquad
    d_\rho=\log\frac{\langle\Omega,e^{-L_\rho}\Omega\rangle}
                           {\langle\Omega,e^{-H_{b+c}}\Omega\rangle}.
$$
$V_\rho$ 在固定 $\rho$ 时有界，$L_\rho$ 自伴且下有界，$d_\rho$ 只是一个实数。则
$$
   \boxed{\qquad
        L_\rho+d_\rho\,1\longrightarrow H_{b+c}
                           \quad\text{强预解式收敛}.
         \qquad}
 \tag{1}
$$
实时间的共轭作用在每个有界算子上强收敛，在紧时间段强一致。特别，取 $c=-b$，可以在新温度反向得到原临界演化。这里不把 $H_b-V_\rho(c)$ 当作两个不同型域的无界能量之差。

## 在同一个近临界格上比两张表

用[两段稿](junction.md)的格上记号，$n=1,2$，分别代表 $I_1,I$，时间长度 $nl/R$。以 $E_n^b$ 表此段单独施加热表 $b$ 的期望，$S^L_n$ 是同段的 $c$ 加权和，$L=W,Y$。$Y$ 用单一水平键。以下上标 $L$ 表示读数种类，$S^L_2$ 在本页表示整两段。取 $F_R,G_R$ 严格正时间的固定磁多项式，令 $B_n=\overline{\theta G_R}\,\tau_{nl/R}F_R$。简写
$$
  m_n^L=E_n^b S_n^L,\qquad
  v_n^L=\operatorname{Var}_{E_n^b} S_n^L,\qquad
  D_n^L(B_n)=e^{-m_n^L-v_n^L/2} E_n^b[B_n e^{S_n^L}] .
$$
先证
$$
      \lim_{\rho\downarrow0}\limsup_{R\to\infty}
                      |D_n^W(B_n)-D_n^Y(B_n)|=0 .
 \tag{2}
$$
把 $S$ 乘共同复参数，$m,v$ 分别乘一次、二次。各阶正是该实际温度下重新居中并扣协方差的全配对。由[替换稿首节](replace.md)的标签条件，在共同外部投影时，[配对 (4)–(5)](pair.md)及[有宽标签的分组](tile.md#仅扣固定距离内的对)都适用。表在有界盒内，长边保留，所有投影半径的上限取在离外磁窗的固定距离以内。故有共同可求和上盖及固定阶稍高于一次的可积性。外磁窗的固定绝对矩由实际温度的局部上盖给出。将所有热位置先分开固定正距，按[局部替换 (1)](replace.md)逐标替换，各收缩常数也可在两个分离小盒同时投影后替换。余下部分一致可积，先逐阶后求和得 (2)。这里没有让两种不同半径的热标签在同一森林上相互碰撞。

对 $Y$，$D_n^Y(1)$ 沿原列有严格正极限。确实令 $f_R(z)$ 为原临界整段按 $b+z c$ 给出的[全扣方差真空整函数](volume.md)，$g_R(z)=\log f_R(z)$ 在零点附近取实分支延拓。则
$$
           D_n^Y(1)=\frac{f_R(1)}{f_R(0)}
                \exp[-g_R'(0)-g_R''(0)/2] .
$$
把线性项和方差项展开即可，原真空标量恰好抵消。由正性及解析传递即得结论。$D_n^Y(B_n)/D_n^Y(1)$ 直接是整段用 $b+c$ 的真实变温磁配对。由 (2)，用 $W$ 的相同比值也有此两步极限。

## 尺度一和二的矩阵元

固定 $\rho$ 送格距。由[平面传递 (1)–(2)](transfer.md)，
$$
        E_n^b[B_n e^{S_n^W}]
           \ \longrightarrow\
          \frac{\langle [G],e^{-n L_\rho}[F]\rangle}
               {\langle\Omega,e^{-n H_b}\Omega\rangle} .
 \tag{3}
$$
这里 $b$ 的温度在整段内齐次于时间。具体地对 $e^{S_n^W}$ 作有界函数的幂展开，固定 $\rho$ 有确定性上盖。每阶把时间求和排序，用格平面乘法强逼近和[截断磁窗 (1)](cutoff.md)的有界连续性。空间表按格胞积分，窗中心可变，用共同面迹矩上盖及平移。格上正负外磁读数直接作 OS 平面投影，收敛见传递稿。所得有序时间积分即 $H_b$ 受有界乘法 $-V_\rho(c)$ 扰动的 Duhamel 展开。$B_n=1$ 时亦同。若 $W$ 换 $Y$，单独的期望不必有极限，但其除以相应真空期望后的极限是 $e^{-n H_{b+c}}$ 的同样归一化配对。

设 $Z_n^L=E_n^b e^{S_n^L}$。核心的标量是
$$
   \log Z_2^L-2\log Z_1^L
       = m_2^L-2m_1^L+(v_2^L-2v_1^L)/2
                                 +\log D_2^L(1)-2\log D_1^L(1).
$$
由[拼段 (1)](junction.md)及 (2)，$W,Y$ 的此差相同到趋零误差。对 $Y$，从两种实际热表 $b+c,b$ 的真空配分比出发，取 $n=2$ 与两次 $n=1$ 的差，线性时间扣除均完全消去。由[时间扣除 (3)](duration.md)得
$$
    \lim_R \frac{Z_2^Y}{(Z_1^Y)^2}
       =\frac{\langle\Omega,e^{-2H_{b+c}}\Omega\rangle}
                  {\langle\Omega,e^{-H_{b+c}}\Omega\rangle^2}
          \frac{\langle\Omega,e^{-H_b}\Omega\rangle^2}
                  {\langle\Omega,e^{-2H_b}\Omega\rangle}.
$$
端点半权适用同一时间扣除。与 (3) 的真空式合用，即得 $L_\rho+d_\rho$ 的时间二真空矩阵元趋于 $H_{b+c}$ 的时间二值。时间一由定义完全相同。再用已得的磁配对比值，两时长均得
$$
    \langle [G],e^{-n(L_\rho+d_\rho)}[F]\rangle
       \ \longrightarrow\ \langle[G],e^{-n H_{b+c}}[F]\rangle,
                             \qquad n=1,2 .
 \tag{4}
$$

## 不要求复合生成元事先有共同下界

在稠密磁多项式测试域上，$A_\rho=e^{-(L_\rho+d_\rho)}$ 的作用由 (4) 弱收敛且范数收敛到 $A=e^{-H_{b+c}}$ 的作用，即逐向量强收敛。尽管每个 $A_\rho$ 都有界，证明并未用全族范数一致。因 $A$ 有界，对稠密域向量 $\xi$ 直接在 $(A+i)\xi$ 上应用预解式恒等式，得 $A_\rho\to A$ 强预解式收敛。函数 $(-\log x+i)^{-1}$ 在 $x>0$ 上于零与无穷两端皆趋零，可延成全实线的 $C_0$ 函数，故得 (1)。实时间幺正群的强收敛在紧时间段一致，可由先截在紧谱区，再用谱测度弱收敛的一致尾界得到。于是共轭作用中时间一所选的确定性标量完全消失。
