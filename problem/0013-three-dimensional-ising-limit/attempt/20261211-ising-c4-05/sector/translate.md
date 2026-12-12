# 单轴响应在任意移动观察窗上只见真空

**ising-05，Lacia，候选证明。** 采用[未平均单轴响应](point.md)、[任意方向不变态](invariant.md)和 06 [零集上的导数 (1)](../../20261211-c4-06-exterior-response/scalar/atom.md)的候选输入。后者仅用于横向远移，取 $F(x,z)=z-x$。本页只讨论由一枚固定源切线的[窄角响应](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)闭张成的原始 $\mathcal J$。

## 结论

对任一 $\xi=[w_j]\in\mathcal J$，令 $x_j$ 为任意时空平移向量。则
$$
   \boxed{\quad [U_j(x_j)w_j]\text{ 的局域态为 }
                   \|\xi\|^2\text{ 倍的目标真空态} .\quad}            \tag{1}
$$
因而在[真面梯度 (1)](trace.md)中对物理有界带代表，可以把沿原光线的上确界换成整个时空的上确界。对于 $A_j$ 为一致有界的局域列、具有共同有界支撑且它及其伴随保持能量紧性，还得到
$$
 \lim_{\mathcal U}\sup_{x\in\mathbb R^{1,2}}
    \left|\langle U_j(x)w_j,A_j U_j(x)w_j\rangle
       -\|w_j\|^2\langle\Omega_j,A_j\Omega_j\rangle\right|=0 .       \tag{2}
$$
这是逐个窗口的结论。积分区域任意增大时未给积分小量。

## 平行推进的强连续性

取 $\Lambda_s$ 将 $n,d,e$ 分别送至 $e^s n,e^{-s}d,e$，酉为 $V_j(s)$。任意 $s_j\to0$ 时，
$$
                 \|(V_j(s_j)-1)w_j\|\longrightarrow0
                              \quad\text{沿超滤}.                   \tag{3}
$$
先对生成列 $w_j=\delta_j^{-1/2} H_{n,g} W_{\delta_j}\psi$ 检查。$W_{\delta_j}$ 由同轴推进和单位换元组成，与平行推进交织。$V_j(s)$ 共轭 $H_{n,g}$ 只添光向倍率 $e^s$。源端 $V_X(s_j)\psi\to\psi$，源动量仍在同一略大的容许紧带，由 [07 窄角 (1)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md#一次密度与法向能量)得 (3)。再用酉性延拓至闭张成。这里未声称换轴的零旋转也有 (3)。

## 纵向或法向远移

写 $x_j=u_j d+v_j n+y_j e$。设 $R_j=\max(|u_j|,|v_j|)$ 沿超滤趋于无穷。令
$$
          v_*=\lim_{\mathcal U}R_j^{-1}(v_j n-u_j d)\ne0 .
$$
先取 $\xi$ 在物理有界能量带上。给定 $h\in\mathbb R$，置 $s_j=h/R_j$ 和 $z_j=U_j(x_j)w_j$。由群协变及 (3)，
$$
     [V_j(s_j) z_j]=U(hv_*)[z_j] .                                \tag{4}
$$
事实上 $(\Lambda_{s_j}-1)x_j\to h v_*$，且在能量紧类中平移向量的 $o(1)$ 可去掉。

尽管 $V_j(s_j)$ 未必在全空间强趋单位，它对局域代数的共轭趋于恒等。具体对 (2) 中的 $A_j$，共轭后的列仍共同局域且与伴随保持能量紧性。$A_j\Omega_j$ 及 $A_j^*\Omega_j$ 是跨纤维强收敛类，见 [07 局部正规稿末节](../../20261211-ising-c4-07-radial-comparison/massless/local.md#无额外局域列)。这样的类在 $V_j(s_j)$ 下只改变 $o(1)$。这是 [07 楔模算子的变化](../../20261211-ising-c4-07-radial-comparison/cone/flip.md#楔模算子的变化) 的推进小参数结论，也可由该处固定推进的强收敛按下段群平均得到。由 [07 局部正规 (2)](../../20261211-ising-c4-07-radial-comparison/massless/local.md#单侧能量带上界)，共轭前后之差在任意固定输入紧带上范数趋零，故在整个序列空间作用相同。

补充群平均细节。对跨纤维强收敛的 $a_j\to a$，沿任一验证此收敛的普通子列，对每个固定 $s$ 有 $\langle a_j,V_j(s)a_j\rangle\to\langle a,V_Y(s)a\rangle$。故以任一固定非负光滑紧支概率窗 $p$ 卷积时
$$
      \limsup_j\|a_j-V_j(p)a_j\|^2
         \le\int p(s)\|a-V_Y(s)a\|^2ds .
$$
而 $V_j(p)a_j$ 对小位移有共同连续模，由 $p$ 的一次范数平移连续性。送窗至单位即得小位移结果。超滤陈述可反设选普通子列，使 $s_j\to0$、强收敛类的可数柱逼近均成立而保留反例。未在不可数角上交换超滤和积分。

由 (4) 得 $[z_j]$ 的局域态沿 $v_*$ 不变。[任意方向不变态 (1)](invariant.md)即给 (1)。

## 仅横向远移

若 $R_j$ 有界，先取 $u_j,v_j$ 的超滤极限，去掉这份固定平移。$y_j$ 也有界时由[单轴真空 (1)](point.md)即得。余下设 $|y_j|\to\infty$。此时直接证明
$$
       [U_j(y_j e)w_j]\in\ker B,\qquad
       B=\mathrm{s}\!\!\lim_{R\to\infty} H'_{n,f_R} .              \tag{5}
$$
对一枚生成列使用 [07 窄角 (2)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md#单点重复读数)的原轴换元。$g$ 可先取紧支，$h$ 为任意非负光滑紧支窗。设 $\rho=\rho_\omega$ 为源内部位置概率。$H_{n,h}$ 在平移后的生成列上的期望，绝对值至多
$$
 C\int \frac{ds}{2s}d\sigma(\omega)\,
     s^3\sup_Y\|\psi(s,Y,\omega)\|^2
       \iint \rho(dx)\rho(dz)\,
               \mathbf1_{\{|z-x\pm\delta_j y_j|\le C'\delta_j\}} .
                                                                    \tag{6}
$$
确实对 $|\rho(g)|^2$ 用 Jensen，在外变量取 $Y=-x+\delta_j y$。$h$ 多出的位移取决于横轴约定，不影响结论。外权可积来自源紧横频。在 $z=x$ 上，指标因 $|y_j|\to\infty$ 最终为零。其余部分由 06 的[零集 (1)](../../20261211-c4-06-exterior-response/scalar/atom.md)，差 $z-x$ 的推前在离零处绝对连续。故删去对角后所得有限测度无原子，任何长度趋零的移动区间所占质量一致趋零。这也处理 $\delta_j y_j\to0$ 和趋于无穷的情形。因 $b$ 带固定，(6) 使 $H'_{n,h}$ 消去平移后向量，取 $h=f_R$ 即得 (5)。由核的闭性、紧支横窗在所需二次范数中的稠密性，(5) 传至整个 $\mathcal J$。

由[固定轴底态 (2)](ground.md)知 (5) 中的向量也给真空。对一般 $\xi$ 以物理能带逼近即可，截断保持 $\mathcal J$。至此各情形均得 (1)。最后取任意趋近上确界的平移列即得 (2) 和真面梯度的加强。

## 局域态的范数

(2) 还可在同一固定有界菱形内对 $\|A_j\|\le1$ 的全部有界局域元取上确界。先限 $w_j$ 在共同物理能带内，按[薄谱带稿 (2)](strip.md#局域有界算子)的同一小时间卷积，使 $A_j$ 和伴随满足保持能量紧性的要求。夹取误差对任意 $x$ 一致，因平移不扩大能带。去卷积再用 $\mathcal L$ 的能量紧性解除 $w_j$ 截断即得。
