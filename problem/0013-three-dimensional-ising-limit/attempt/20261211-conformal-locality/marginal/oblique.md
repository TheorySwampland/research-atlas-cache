# 反轴坐标给移动角带的联合绝对连续

Lacia。采用[移动角带 (1)](label.md)的模型和输入，特别是[两份余量 (1)](residual.md)在两楔支撑上的版本。另用 07 [Pauli–Lubanski 公式 (2)][frame]。频带比较中借用 03 [对数相位 (5)][phase]的做法，这里换作反轴的横位置。仍取 $2ab=k^2+M^2,\ J=MS$，无真空内部变量。只需反轴可见份额严格正，不用该轴上全部一阶矩或二阶矩。

## 结论

设 $w_i$ 满足移动角带稿 (1)。取正数 $L_i\to_\omega\infty$ 使 $\|\mathbf1_{|J_i|< L_i}w_i\|\to_\omega0$。令 $K$ 为避开零的有界闭横动量区间，$0<\epsilon_i\to_\omega0$ 且 $\epsilon_i\sqrt{L_i}\to_\omega\infty$。任取变化的可测集 $S_i\subset K\times\mathbb R$，假设其第二坐标加宽 $\epsilon_i$ 后满足
$$
       \lim_\omega\sup_{a'\in\mathbb R}
          |(S_i+\{0\}\times[-\epsilon_i,\epsilon_i])
                         \cap(K\times[a',a'+1])|=0 .                 \tag{1}
$$
用二维 Lebesgue 外测度，必要时以开集覆盖。则
$$
 \boxed{\quad
       \lim_\omega\int_K
          \left\|\mathbf1_{\{(k,\ell_i(k))\in S_i\}} w_i\right\|^2 dk=0 ,
       \qquad \ell_i(k)=\log\frac{2|J_i|}{k^2+M_i^2} .
      \quad}                                                        \tag{2}
$$
$J_i=0$ 略去。薄集允许依赖横动量，第一坐标不用加宽，第二坐标可以有任意多段。固定 $k$ 处不由此得到 (2)。用固定周期将第二坐标折叠到圆周时，任一联合弱极限对 $dk\,d\ell$ 绝对连续。确实对零测紧集先取趋零宽度的开邻域。在固定邻域上先用弱收敛及开集不等式，若极限质量为正即可对角违反 (1)–(2)。在各有界窗保留整轴并将 $\ell$ 平移任意常数也同样。

## 反轴的可见横坐标

原轴用 $db\,dk/b$，反轴用 $da\,dk/a$，在反轴标架记 $Y_d=i\partial_k$，横位置在适当定向下为 $Y_d+x$。$x$ 从内部概率 $\mu_d$ 抽取。原网有
$$
       H_{d,g}/a=\int g(Y_d+x)\,\mu_d(dx),\qquad
              Y_d=G_d/a .
$$
当 $a>0$ 时使用第一式，$G_d$ 为反轴零旋转。有限能量且 $k$ 离零的波满足 $a$ 离零。

取 $0\le\gamma_R\le1$ 单调趋一，支在 $[-2R,2R]$。对 $\eta>0$ 记
$$
           P_{i,R,\eta}
           =\mathbf1_{\{H_{d,\gamma_R}/a\ge\eta\}} .
$$
这些投影与 $Y_d$ 强对易。不要求它们保持 $k$ 带。若 $v_i=\varphi(b,k)\otimes w_i$，$\varphi$ 光滑紧支，$b>0$ 且 $k$ 离零，则
$$
  \boxed{\quad
       \inf_{R<\infty,\ \eta>0}\lim_\omega
           \|(1-P_{i,R,\eta})v_i\|=0 .
       \quad}                                                       \tag{3}
$$
在 $\mathcal T$，$H_{d,\gamma_R}/a$ 先固定 $R$ 有强传递，再趋 $a_0/a$。因 $2ba_0\ge k^2$，此极限在 $v$ 上严格正。可先截质量上端，再用谱下端的连续窗逼近。这里仅用 (3)，并不把 $a_0/a$ 当作一。

还对任意 Borel 集 $I\subset\mathbb R$ 有
$$
        \|\mathbf1_{k\in I}P_{i,R,\eta}\|
                       \le C\eta^{-1}\sqrt{R |I|}.                   \tag{4}
$$
确实可将 $H_{d,\gamma_R}/a$ 表成压缩 $V^*\gamma_R(Y_d+x)V$。其中 $V$ 为在内部位置谱上再抽一次 $x$ 的等距，独立于反轴外变量，故与 $k,Y_d$ 交织。每个 $x$ 上，长度 $4R$ 的横坐标区间到 $I$ 的 Fourier 核有 Hilbert–Schmidt 范数至多 $C\sqrt{R |I|}$，其余重数张量恒等只按算子范数读。再在 $P_{i,R,\eta}$ 的像上除以 $H_{d,\gamma_R}/a$ 即得。这里不需要选一个位置原子。

## 位置频带的整列比较

取实光滑单位二次范数窗 $h$，支在 $(-1,1)$，$h_\epsilon(x)=\epsilon^{-1/2}h(x/\epsilon)$。先将 $w_i$ 截在 $M_i\le H$，$H<\infty$ 固定且取在极限质量测度的连续点，记截后外波为 $u_i$。则
$$
 \boxed{\quad
    \int_{\mathbb R}\!
       \|h_{\epsilon_i}(\log|Y_d|-t)u_i-
                       h_{\epsilon_i}(\ell_i(k)-t)u_i\|^2 dt
                                  \ \longrightarrow_\omega\ 0 .
      \quad}                                                        \tag{5}
$$
第一项按反轴的谱演算，第二项是原轴中的普通乘法。$Y_d$ 无零原子。在 (5) 中先忽略 $|J_i|<L_i$ 的项，代价由积分后的等距性控制。$J_i$ 与两种标架的群生成元强对易。

按 07 标架公式，在原轴上
$$
       Y_d=i\left(\partial_k+\frac{k}{a}\partial_b\right)
                     +\frac{J_i}{ab} .
$$
改变自旋方向时末项可反号。逐质量、自旋纤维写 $N=|J_i|$，$P=Y_d/N$，$P_0=\pm 2/(k^2+M_i^2)$。在所用光滑外波紧支上 $|P_0|$ 留在固定正紧段。对固定光滑紧窗 $p$，
$$
    \|(p(P)-p(P_0))z\|
          \le C_p N^{-1}\|z\|_{H^1}
$$
对同支撑外测试成立。将 $p$ 写为 Fourier 积分，$P-P_0$ 只在 $e^{isP_0}z$ 上求导，费用至多 $C(1+|s|)/N$ 乘所示范数。取 $p$ 在 $P_0$ 的值域附近等于 $\log|x|$，再以稍窄的平台截断 $P$，由 Duhamel 得
$$
       \|\big(|P|^{i\tau}-|P_0|^{i\tau}\big)\varphi\|
                  \le C_\varphi(1+|\tau|)^2/N .
$$
平台外的误差由同一比较用于平台本身控制。乘 $N^{i\tau}$ 恢复两个对数。给 (5) 左端对 $t$ 用 Plancherel，变量换为 $\tau=\lambda/\epsilon_i$，以 $|\widehat h(\lambda)|^2$ 积分。对固定 $\lambda$ 用 $\epsilon_i^2 L_i\to_\omega\infty$，再用共同上盖或 Schwartz 矩，得 (5)。这种比较不按频带数求误差。

## 合并

在 $K$ 上选 $\varphi$ 使 $\int|\varphi(b,k)|^2db/b=1$，在稍大闭段 $K'$ 外为零，$K'$ 仍不交零。以 $I_{i,t}$ 表 (1) 加宽集在第二坐标 $t$ 的截面。左端 (2) 截质量后的积分至多为
$$
        \int\|\mathbf1_{k\in I_{i,t}}
                         h_{\epsilon_i}(\ell_i(k)-t)u_i\|^2\,dt .
$$
由 (5) 改用 $\log |Y_d|$。然后插入 $P_{i,R,\eta}$，所添二次范数开根代价至多为 $\|(1-P_{i,R,\eta})u_i\|$，因为同 $Y_d$ 对易。这里 $u_i$ 也满足 (3)，固定 $H$ 的锐截断因连续点选择可用连续乘子逼近，而原轴内部质量的连续有界演算保持 $\mathcal T$。由 (4)，余下的平方上盖为
$$
      C_{R,\eta}\int |I_{i,t}|
                         \|h_{\epsilon_i}(\log |Y_d|-t)u_i\|^2dt .
$$
此处投影已经在右边去掉。固定 $R,\eta$，由 (5) 又可换回 $\ell_i(k)$，因 $|I_{i,t}|\le |K|$。逐 $M_i,J_i$，$\partial_k\ell_i=-2k/(k^2+M_i^2)$ 在 $K'$ 的模有固定正下界，且 $\ell_i(K')$ 在某个长度一致有界的段内。故对每个 $t$ 在 $K'$ 上积分 $|h_{\epsilon_i}(\ell_i(k)-t)|^2$ 仅付共同常数，所需 $t$ 范围也只用一致多个单位段。于是由 (1) 得最后一式趋零，常数可随 $H,R,\eta$ 变。用 (3) 去掉插入误差，再送 $H$ 到无穷即证 (2)。

**范围。** 对第二变量一个与 $k$ 无关的薄集，单靠 $k$ 积分已有初等上盖。这里额外得到的是任意联合薄集，尤其容许在各 $k$ 上作不同的相消相位选择。未知能否去掉对数带的最小加宽，或在所有固定 $k$ 上取得绝对连续。

[frame]: ../../20261211-ising-c4-07-radial-comparison/commutator/spin.md
[phase]: ../../20261211-ising-c4-03-even-channel/cone/phase.md
