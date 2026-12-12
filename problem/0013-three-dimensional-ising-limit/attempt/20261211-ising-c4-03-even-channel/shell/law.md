# 大角速率下实验室角的离散概率律

ising-max-03，Lacia。2026-12-12 UTC。题定实际切线，沿用[稀疏角频 (3)](azimuth.md)、07 [窄角相位][angle]（Git blob `4c7df096d290`）的正质量标架。此页只用原网 Poincaré 表示。取 $\partial_\phi b=k/\sqrt2$ 和 $J_{\rm lab}=i\partial_\phi+J/(\sqrt2 b)$ 的角号，$J=MS$。

## 逐质量的公式

在每枚联合谱值 $M>0,\ S\in\mathbb Z$ 上，取固定单位外波 $\varphi\in C_c^\infty((0,\infty)\times\mathbb R)$，测度 $db\,dk/b$。令
$$
     \int l(x)\,\rho_\varphi(x)\,dx
            =\int l(1/(\sqrt2 b))|\varphi(b,k)|^2\,\frac{db\,dk}{b}.
$$
这是支在正紧段的光滑概率密度，与内部质量无关。记 $p_\ell$ 为 $J_{\rm lab}$ 在该波上的整数频率概率。若 $|J|=N\ge1,\ M\le C$，则
$$
   \boxed{\quad
      \sum_{\ell\in\mathbb Z}
       \left|p_\ell-\int_{\ell-1/2}^{\ell+1/2}
                       \rho_\varphi(u/J)\,\frac{du}N\right|
                                    \le C_{\varphi,C}/N .
          \quad}                                                    \tag{1}
$$
允许 $M$ 向零趋近，外波可以跨越 $k=0$。若反转角号也同时反转 $\ell$。

令 $a=(M^2+k^2)/(2b)$，$p_x=(a-b)/\sqrt2$。转过 $\theta$ 时评价点为
$$
       b_\theta=b\cos^2(\theta/2)+a\sin^2(\theta/2)
                             -k\sin\theta/\sqrt2,\qquad
             k_\theta=k\cos\theta-p_x\sin\theta .
$$
记 $c=\cos(\theta/2),\ s=\sin(\theta/2)$，有
$$
     bb_\theta=(bc-ks/\sqrt2)^2+M^2s^2/2,\qquad
     e^{iJ\Phi_\theta}=
        \left(\frac{bc-ks/\sqrt2+iMs/\sqrt2}
                   {bc-ks/\sqrt2-iMs/\sqrt2}\right)^S .
$$
后一式与旋转微分式一致，因为 $\partial_\theta\Phi_\theta=1/(\sqrt2 b_\theta)$、$\Phi_0=0$。用整数 $S$ 消除绕行的支路。沿 $Z=c\partial_b-s\partial_k/\sqrt2$，
$$
            Z\Phi_\theta=
                    \frac{-\sqrt2 s(c^2+s^2/2)}{bb_\theta} .
$$
在两份外波相遇处 $b,b_\theta$ 都在固定正紧段，故 $|Z\Phi_\theta|\gtrsim |s|$。此式及其固定阶外导数都有 $O(|s|)$ 上盖，不用避开 $k=0$ 或 $c=0$。

写 $\Psi(\theta)=\sum p_\ell e^{i\ell\theta}$。它是 $\overline{\varphi(b,k)}\varphi(b_\theta,k_\theta)e^{iJ\Phi_\theta}$ 的积分。外波重叠处对 $Z$ 分部，得对 $|\theta|\le\pi$
$$
        |\partial_\theta^a\Psi(\theta)|
          \le C_{a,L}N^a (1+N|\theta|)^{-L},
                           \qquad a,L\ge0\text{ 整数} .              \tag{2}
$$
角导数作用于指数只带出 $J$ 和 $b_\theta$ 的光滑有界系数。对固定 $|\theta|\le c_0$，$c_0$ 充分小，连同两次角导数可进一步比较
$$
          \Psi_0(\theta)=\int e^{iJ\theta x}\rho_\varphi(x)\,dx.
$$
具体以参数 $u=N\theta$ 微分。两振幅之差和 $J\Phi_\theta-J\theta/(\sqrt2 b)$ 在 $a=0,1,2$ 次 $u$ 导数及任意固定外导数下至多 $C(1+|u|)^2/N$。相位之间线性插值，同一方向的相位导数仍有 $c|u|$ 下盖，因两端同号且各有下盖。此处 $b_\theta$ 在原外波支撑上就有正下界。对相位差积分一次插值导数，再作任意多次外变量分部，得
$$
  |\partial_u^a(\Psi(u/N)-\Psi_0(u/N))|
                 \le C_L N^{-1}(1+|u|)^{-L},\quad |u|\le c_0N.
$$
把 $\Psi_0$ 按 $2\pi$ 周期求和。主段以外的误差由 (2) 和光滑密度的快降给出。故差的 Fourier 系数至多 $C N^{-2}(1+(\ell/N)^2)^{-1}$，用两次分部即可。周期和的系数为 $N^{-1}\rho_\varphi(\ell/J)$。用一阶导数比较格点与单位格积分，误差求和 $O(N^{-1})$，得 (1)。

## 远参考试腿

令 $w_i$ 为质量高端谱紧、$|J|$ 的每个固定低带范数趋零的有界列。于是 $\varphi\otimes w_i$ 的普通角分布与下述测度的全变差趋零。先按 $w_i$ 的 $J$ 谱测度取有号 $j$，独立按 $\rho_\varphi$ 取 $x$，读 $jx$ 的最近整数。质量谱先截到固定上界，$|j|$ 先去固定小段，再按 (1) 和谱积分。一般固定单位外波由普通逼近及密度的 $L^1$ 收缩性同样成立。特别允许用[投影乘积 (4)](product.md#全一分支的后果)的磁权直积分中各枚非零平滑试腿，或任意固定外波。

因此对任意变动角频集合 $A_i$，若
$$
     \lim_{L\to\infty}\limsup_i
           \sup_{N\ge L}
           \frac{\#\{\ell\in A_i:N\le|\ell|\le2N\}}{N}=0 ,
$$
则
$$
               \boxed{\quad
                 \|\mathbf1_{J_{\rm lab}\in A_i}
                           (\varphi\otimes w_i)\|\to0 .
                         \quad}                                    \tag{3}
$$
此处无需控制每个平移短窗中的个数。对光滑紧支 $\varphi$，条件正好使每个大 $|j|$ 上离散密度所见的质量一致趋零，因为其支撑只用固定个数的相邻二幂角带。一般外波仍按逼近。与[稀疏角频](azimuth.md)相比，这里使用外波固定，不能从仅有 $Q_n$ 紧尾推出 $b$ 上的共同光滑性。

[angle]: ../../20261211-ising-c4-07-radial-comparison/commutator/low.md
