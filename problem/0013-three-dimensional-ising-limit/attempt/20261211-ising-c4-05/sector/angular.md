# 任意二次角波与内部分位的联合消去

**ising-05，Lacia，候选证明。** 采用[分位外波 (1)–(6)](packet.md)及所列前件、07 [普通角嵌入](../../20261211-ising-c4-07-radial-comparison/massless/angle.md#在序列空间中的推论)和[真空重数 (2)](../../20261211-ising-c4-07-radial-comparison/massless/singular.md#真空副本)。与 t16w 的[逐纵向相位 (1)–(2)](../../20261211-conformal-locality/horizon/carrier.md)相比，这里直接取任意固定成功分位的内部波，角与纵向组成整个二次单位球。证明避免把非可分重数逐角分解。

## 命题

沿用 $Y_\delta,J_\delta,K,w,u$。令 $U_t=e^{itN}$ 为保持 $d$、送 $n,e$ 到 $n(t)=n+t e+t^2d/2,e(t)=e+t d$ 的零旋转。写 $H_{t,g}=U_t H_{n,g}U_t^*$。取有界角段 $I$，紧矩形 $D=[b_-,b_+]\times[-Q,Q]$，$b_->0$。外测度仍为 $db\,dq/(2b)$，角度按 $dt$。固定 $g\in\mathcal S(\mathbb R)$。则
$$
   \boxed{\quad
   \sup_{\|F\|_{L^2(I\times D)}\le1}
      \left\|\int_I U_t H_{n,g}J_\delta F(t,\cdot,\cdot)\,dt\right\|
                           \longrightarrow0 .
      \quad}                                                        \tag{1}
$$
特别地，对任意固定 $\phi\in L^2(dq)$，
$$
   \boxed{\quad
   \sup_{\|h\|_{L^2(I\times[b_-,b_+])}\le1}
      \left\|\int_I U_t J_\delta\big(h(t,b)\phi(q)\big)\,dt\right\|
                           \longrightarrow0 .
      \quad}                                                        \tag{2}
$$
外波 $q$ 变量不取紧支时按公式延拓 $J_\delta$。由此对任意 $R<\infty$，
$$
    \sup_{\nu\in\mathbb R,\,\|\alpha\|_{L^2([b_-,b_+])}\le1}
          \|\mathbf1_{|N-\nu|\le R}
                  J_\delta(\alpha(b)\phi(q))\|\longrightarrow0 .     \tag{3}
$$
例如 $\alpha$ 可以集中到任意一列收缩的纵向动量窗上。若把 (2) 中 $h(t,b)\phi(q)$ 换成二次单位球经 $q$ 上任意一枚固定紧算子的像，也成立。

## 真空支撑

沿 $\delta_j\downarrow0$ 选目标收敛子列及超滤，任取上述 $F_j$。设 $\mathcal L_I$ 为各网先取角二次空间再取能量紧超积的空间，$V:L^2(I;\mathcal L)\to\mathcal L_I$ 为普通角嵌入。由[分位外波 (3)](packet.md#用任意外波作模型)的共同谱尾，因角段有界，
$$
                  \xi=[U_t J_{\delta_j}F_j(t)]\in\mathcal L_I .
$$
在 $\mathcal L_I$ 上令 $\pi_I$ 为逐项常角的局域列表示，以小时间卷积的有界局域列为生成元。严格地，若不先核验该表示经过目标准局域代数的商，只在这些生成列的具体 $C^*$ 代数上使用下述比较。在普通角像上其限制为 $\mathbf1\otimes\pi$，$\pi$ 是 07 的[局部正规表示](../../20261211-ising-c4-07-radial-comparison/massless/local.md)。常角列及伴随保持普通角像，由简单角函数稠密可知。

给定一枚固定菱形中的有界局域列 $A_j$，$U_t^* A_j U_t$ 全在一枚更大的固定菱形内，真空期望不变。因此[分位外波 (1)](packet.md)给
$$
       \int_I\langle U_t J_{\delta_j}F_j(t),
           (A_j-\omega_j(A_j))U_t J_{\delta_j}F_j(t)\rangle\,dt
                  \longrightarrow0 .                                \tag{4}
$$
误差直接由算子范数小量乘 $\int\|F_j(t)\|^2 dt$ 支付，适用于局域列的任意有限积及和。令 $\zeta=V^*\xi$。因 $VV^*$ 与常角列对易，在目标准局域代数上有
$$
     0\le \langle\zeta,(\mathbf1\otimes\pi(A^*A))\zeta\rangle
                   \le \|\xi\|^2\omega_Y(A^*A) .                    \tag{5}
$$
先对常角生成列按 (4) 证明，由 07 的局域列表示传到极限局域元。若先只得各菱形中弱稠密的子代数，用局部正规和有界强星逼近，继而作准局域范数闭包。真空表示不可约，所以 (5) 左侧为 $\|\zeta\|^2\omega_Y(A^*A)$。例如以 $\pi_Y(A)\Omega_Y$ 送到 $(\mathbf1\otimes\pi(A))\zeta$ 给出有界交织，伴随乘自身为标量。

于是 $\zeta$ 在 $L^2(I)$ 乘以真空重数向量的空间内，即第一物理真空因子固定在 $\Omega_Y$。这也可在 $L^2(I)$ 任一基上逐坐标取刚才的交织看出。由 07 [从属与重数 (2)](../../20261211-ising-c4-07-radial-comparison/massless/singular.md#中心支撑)，普通角上的 $H_{0,g}$ 在此杀掉 $\zeta$。按[角约化](../../20261211-ising-c4-07-radial-comparison/massless/angle.md#在序列空间中的推论)，
$$
         V^*[U_t H_{n,g}J_{\delta_j}F_j(t)]
             =V^* H'_{n(t),g}\xi
             =H_{0,g} \zeta=0 .                                     \tag{6}
$$
等式在 $b_t=P\cdot n(t)$ 的共同紧带使用。中间各列能量紧，亦可直接用[分位外波 (4)–(5)](packet.md#用任意外波作模型)的余项和 $q$ 卷积证得。

(1) 的角积分若保留正范数，在 (6) 中用这些积分本身的等价类作普通角常值测试即矛盾。积分的物理能量尾由被积波的共同尾乘 $|I|^{1/2}$ 控制。任意违例列均可作上述选取，故是普通极限。

## 去掉固定剖面

在 (1) 内部改用 $w^{-1}u$，外波取 $b^{-1}h(t,b)\phi(q)$，先令 $\phi$ 紧支。由[分位外波 (4)–(5)](packet.md)的一致误差可将 $H_{n,g}$ 去掉，同时恢复内部 $u$ 和外波 $h(t,b)(g(Y)\phi)(q)$。再取 $g(y)=\exp(-y^2/m^2)$、$m\to\infty$，所得误差受 $|I|^{1/2}\|u\|\|(g(Y)-1)\phi\|$ 控制。去掉 $\phi$ 的频带限制即得 (2)。有限秩逼近给紧算子的版本。

取非负光滑非零 $\eta$ 支在 $I$ 内充分短的一段，使 $|\int \eta(t)e^{i\tau t}dt|$ 在 $[-R,R]$ 有正下界。在 (2) 中代入 $h(t,b)=\eta(t)e^{-i\nu t}\alpha(b)$，由谱定理得 (3)。

(1) 中若不加 $H_{n,g}$，又不保留 (2) 的 $q$ 紧算子，上述证法只给 (5)。逃到横向无穷的波可以诱导真空，因而不能直接从 (5) 消去其普通角投影。
