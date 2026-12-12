# 零纵站上反向零旋转后的长度逃逸

Lacia。题定三维临界零场自由态。采用[无角速率上盖的纵坐标 (1)–(5)][order]、[全一障碍的单个纵站 (1)–(4)][one]、[两端紧化 (1)–(3)][ends]及 t16v [反向标架 (4)][frame]的候选前提。只在指定慢尺度所读的纵坐标集中于零的向量上使用。无需额外假定超积上有完整的强连续 Lorentz 作用。

## 结论

取内部质量和长度都谱紧的列 $h=[h_i]\in\mathcal K_c$，即两上端尾都可沿固定超滤去掉。$\mathcal J=MS$ 是内部质量乘静止自旋。用 $b>0$、$k$ 的普通外波 $z\in L^2(db\,dk/b)$，令 $\xi_i=z h_i$。在实验室固定零轴 $n$，反向零旋转 $R_\theta$ 使 $n\mapsto n+\theta e+\theta^2 d/2$，令 $V=[U(R_{\theta_i})]$，$\theta_i\to0$。它在能量紧空间 $\mathcal L$ 上酉，和三种物理平移对易。先取 $\theta_i\ne0$，用 $N_i=1/|\theta_i|$ 读[完整纵坐标][one]。假定
$$
         \widetilde\rho(\{\zeta=0\}) h=h .
                                                                    \tag{1}
$$
$Y=i\partial_k,\ G=bY,\ Q=b(Y^2+\Lambda^2)$，最后一项为原二次剖面。令 $P_{\rm tight}$ 是到 $\mathcal L$ 中 $b>0$ 且 $Q$ 谱尾紧的部分的正交投影。则
$$
  \boxed{\qquad
       \|P_{\rm tight} V\xi\|^2
            \le\|z\|^2\lim_{\epsilon\downarrow0}\lim_\omega
                    \|\mathbf1_{|\theta_i^2\mathcal J_i|\le\epsilon}
                                                           h_i\|^2 .
         \qquad}                                                    \tag{2}
$$
这里不要求 $|\theta_i^2\mathcal J_i|$ 甚至 $|\theta_i\mathcal J_i|$ 有共同谱上盖。若第一种谱紧，则 (2) 可以只把左边的投影换成转后仍然 $\Lambda$ 谱紧的部分，因为这时转后 $Y$ 谱自动紧。

因此若 (1) 在每个慢尺度成立，且每份趋于零的反向零旋转都保住原二次剖面的紧性，只要有一枚固定非零外波即可，便有
$$
                  \lim_{L\to\infty}\lim_\omega
                         \|\mathbf1_{|\mathcal J_i|>L}h_i\|=0 .     \tag{3}
$$
对超滤中的“每份”可直接要求角列与尺度列分别沿超滤趋零及趋无穷。确实否则选一条沿超滤慢增的 $L_i$，使 $|\mathcal J_i|>L_i$ 的质量有正下盖，再取 $|\theta_i|=L_i^{-1/2}$ 即与 (2) 矛盾。没有从零站自动得到所加的真二次剖面紧性。

## 先只传有限横窗

先令 $z$ 光滑紧支在正 $b$ 带及有界 $k$ 带。令 $\rho_0$ 为有限纵坐标的实验室测度。在共同有界 $b$ 带内，$0\le\rho_0(1)\le b$。按[原序列换轴 (3)][order]，$V$ 使其坐标作剪切 $(\xi',y)\mapsto(\xi',y-s\xi')$，$s=\lim_\omega N_i\theta_i=\pm1$。这里 $\xi'$ 是慢纵坐标，和向量 $\xi$ 区分。据 (1)，$\rho_0(\mathbf1_{\xi'=0})$ 在 $\xi$ 上等于 $b$，故在 $V\xi$ 上也等于 $b$。因有限横窗的 $\rho_0(g(y))$ 对非负 $g$ 至多是 $H_g$，又因 $H_1=b$ 给上盖，二者在这整个零站上相等。可先用非负紧窗，余量按 $b-\rho_0(1)$ 控制。零站约化这些算子，由读数对易及余量消去得
$$
                    e^{ic H_g} V\xi=V e^{ic H_g}\xi
                      \qquad(c\in\mathbb R,\ g\in C_c^\infty
                                                     \text{ 实}).   \tag{4}
$$
这一步不需要 $V\xi$ 有长度紧性。

取 $l_R(y)=y\gamma(y/R)$，$0\le\gamma\le1$ 紧支且在 $[-1,1]$ 为一。在原网有
$$
                 |H_{l_R}-G|\le Q/R ,
$$
三者强对易，由质心零和 $|l_R(y)-y|\le y^2/R$ 即得。故 $e^{icH_{l_R}}$ 在每个 $Q$ 紧向量上趋于 $[e^{icG}]$。取任一 $Q$ 紧且 $b>0$ 的测试 $\eta$，由 (4)，
$$
      \langle\eta,V\xi\rangle
                  =\langle [e^{icG}]\eta,V[e^{icG}]\xi\rangle
                                      \qquad(c\in\mathbb R).         \tag{5}
$$
只对原测试及原输入取第一矩，未在转后的向量上取它。

## 平均与二阶相位

取非负 $\chi\in C_c^\infty(\mathbb R)$，积分为一，$\chi_L(c)=L^{-1}\chi(c/L)$，$L\ge1$。对固定 $L$，(5) 右边的原列矩阵元对 $c$ 有沿超滤的一致连续模。因为 $Q$ 谱紧且 $b$ 上端紧，$G^2\le b Q$ 保证两端的 $G$ 谱紧。故可在原列先积分再取超滤值。令
$$
       W_{i,L}=\int\chi_L(c)e^{-icG_i}U(R_{\theta_i})e^{icG_i}\,dc .
$$
于是 $|\langle\eta,V\xi\rangle|\le \|\eta\|\lim_\omega\|W_{i,L}\xi_i\|$。

在内部谱 $M\le D$ 先作计算，因 $G$ 和旋转均保持质量，最后原输入可撤去 $D$ 截断。用输出坐标 $(b,k)$ 写旋转，输入在逆换元处取值，另乘
$$
       \exp(i\mathcal J\,\varphi_\theta(b,k,M)),\qquad
       \varphi_\theta(b,k,M)=
             \int_0^\theta
                    \frac{du}{\,b-u k+u^2(k^2+M^2)/(4b)\,}.
                                                                    \tag{6}
$$
采用[t16v 标架 (4)][frame]，若有号自旋取相反定向，以下相位整体反号不影响估计。$e^{icG}$ 将函数在 $k-cb$ 取值。故在被积式中，(6) 要用 $k+cb$ 代 $k$。非相位部分的外波在 $D,L$ 固定时于普通范数一致趋于 $z(b,k)$。确实两份相反的 $k$ 平移之间只剩一个趋于恒等的外变量变换，支撑保持在共同的正 $b$ 紧段及有界 $k$ 带，$z$ 一阶光滑即可。没有把 (6) 的相位换成有限阶 Taylor 多项式。

在此紧片上，直接求导得
$$
  \partial_c\varphi_\theta(b,k+cb,M)
       =\frac{\theta^2}{2b}+O_{D,L,z}(|\theta|^3),
       \qquad
  \partial_c^2\varphi_\theta(b,k+cb,M)=O_{D,L,z}(|\theta|^3).
$$
因此原列先按 $c$ 分部一次，得
$$
 \left|\int\chi_L(c)e^{i\mathcal J\varphi_\theta(b,k+cb,M)}\,dc\right|
      \le \min\!\left(1,\frac{C_z/L+O_{D,L,z}(|\theta|)}
                                       {|\theta^2\mathcal J|}\right)
$$
于 $\theta^2\mathcal J\ne0$。分母的首项常数只用 $z$ 支撑的 $b$ 上界，固定 $L$ 后再送 $i$ 即可。按 $|\theta_i^2\mathcal J_i|\le\epsilon$ 和余部切分，余部在范数上的上极限至多为 $C_z\|h\|/(L\epsilon)$。先取固定 $D,L$ 的超滤极限，再撤 $D$、送 $L\to\infty$ 和 $\epsilon\downarrow0$。这给 (2)，一般 $z$ 用稠密性。$|\theta_i^2\mathcal J_i|$ 谱紧时另固定其上截断，对未作 $c$ 平移的 (6) 有 $\partial_k\varphi_\theta=O_{D,z}(\theta^2)$，故输出的 $Y$ 谱紧。此时 $\Lambda$ 截断和 $Y$ 对易，前述投影的替换成立。

**余缺。** 零站和 (4) 只保证转后可见的全部有界横读数。原列一个趋零的质量份额可以有发散的横位置。由 (5) 不能单方面令 $\eta=V\xi$，除非先证明相应的第一矩在转后仍有正确极限。

[order]: ../disk/order.md
[one]: ../disk/one.md
[ends]: ../horizon/ends.md
[frame]: ../../20261211-tangent-uniqueness/harnack/rotation/drift.md
