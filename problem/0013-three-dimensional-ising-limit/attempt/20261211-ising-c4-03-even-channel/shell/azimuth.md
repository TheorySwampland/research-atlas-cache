# 真实抛物线紧尾上的稀疏空间角频

ising-max-03，Lacia。2026-12-12 UTC。固定题定模型的实际磁切线列。使用[内部波 (1)–(2)](../wing/internal.md)、[投影乘积 (1)](product.md) 和 t16w [反向零旋转的外微分式][radon]（Git blob `1a9e97b77345`）的候选前提。取原列空间转动生成元 $J_{\rm lab}$，内部仍用 $J=MS$。后者与前者不同。本稿不要求是纯旁观。t16x [稀疏实验室角 (1)][sparse]（`5b03fec2a043`）先在纯旁观上处理了 $d<1/2$，此处用另一个机制。

## 稀疏度低于一

取任意物理能量 $D$ 与一根轴 $Q_n$ 分别谱紧的有界列 $z_i$。若 $A_i\subset\mathbb Z$，$0\le d<1$，所有 $m\in\mathbb R,\ T\ge1$ 都有
$$
                      \#(A_i\cap[m-T,m+T])\le C T^d ,
$$
则
$$
   \boxed{\qquad
       \lim_{L\to\infty}\limsup_i
           \|\mathbf1_{\{J_{\rm lab}\in A_i,\,|J_{\rm lab}|>L\}}z_i\|=0 .
          \qquad}                                                   \tag{1}
$$
这条尾不需要[投影乘积](product.md)。若 $z_i$ 在物理强副本上弱零，另用该页时可删去 $|J_{\rm lab}|>L$。后者因为每一固定实验室角投影的像都在空间转动连续部分。该连续投影与本轴的一参数零旋转连续投影之乘积还需辨认。下文给出低角的单独论证。

## 光向动量小段

去真空，适配 $n$ 的外变量为 $b>0,k$，测度 $db\,dk/b$，
$$
          a=(M^2+k^2)/(2b),\qquad
          D=(b+a)/\sqrt2,\qquad Y=i\partial_k .
$$
因 $Q_n\ge bY^2$ 且强对易，$\sqrt b\,Y$ 谱紧。$D$ 给 $b$、$k/\sqrt b$、$M/\sqrt b$ 的上端紧。将 $b$ 分为 $b=\rho^2 x,\ 1\le x<4$ 的二幂格，$\rho$ 走二幂、至多固定常数。写 $k=\rho u,\ M=\rho m$。在每一格用 $\rho^{1/2}$ 将外测度变为 $dx\,du/x$。于是对给定精度，整列可一致地用固定有限项之和逼近，每项在各格为
$$
        f(u)\,v_\rho(x),\qquad
        f\in C_c^\infty(\mathbb R\setminus0),\quad m\le C
              \text{ 于 }v_\rho,\qquad
              \sum_\rho\|v_\rho\|_{dx/x}^2\le C' .                \tag{2}
$$
$v_\rho$ 值在整个内部空间中，允许任意 $x$ 高频及与静止自旋纠缠。为证 (2)，先同时截 $b,M/\sqrt b$，保留 $u$、对偶频率的共同紧尾。对 $u$ 空间先后作位置、频率两份固定截断，乘积是 Hilbert–Schmidt。用有限秩及光滑紧支避零的输出波逼近，系数分析算子在全部格上相同。这样删去 $u=0$ 邻域不需输入的额外光滑性。正负 $u$ 分开，以下只取一份符号。

## 固定质量、自旋的混合导数

按角度定向使
$$
       J_{\rm lab}=(L_*-G)/\sqrt2
           = i\partial_\phi+J/(\sqrt2 b),\qquad
           \partial_\phi b=k/\sqrt2,\quad
        k^2=2\sqrt2 b D-2b^2-M^2 .
$$
这是[内部稿](../wing/internal.md#证明)的两个零旋转相减。$D$ 固定时 $\phi$ 是物理动量角。由 $M>0$、整数静止自旋，角上谱为整数。固定一个有号自旋和质量后，在普通角每行上投到模为常数的特征函数，其相位沿该弧由微分式确定。外测度为常数乘 $dD\,d\phi$。因此对 (2) 的一格，输出第 $\ell$ 行的范数为下式在 $D$ 上的二次范数，允许固定常数及依赖 $D$ 的模一因子，
$$
       T_{\ell,\rho}v(D)=\rho^{1/2}\int_1^4
               e^{i\Phi(D,x)}a(D,x)v(x)\,dx .
$$
这里 $u=u(D,x)$ 有给定符号，满足 $u^2=2\sqrt2 xD-2\rho^2 x^2-m^2$。振幅含 $f(u)/|u|$，支在 $0<c\le|u|\le C$ 和有界 $D$ 内，固定阶导数统一有界。按相位符号之一有
$$
     \partial_x\Phi=\frac{\sqrt2}{u}
                 \left(\rho\ell-\frac{J}{\sqrt2\rho x}\right),
       \qquad
     \partial_D\partial_x\Phi=\frac{-2x}{u^3}
                 \left(\rho\ell-\frac{J}{\sqrt2\rho x}\right).
                                                                    \tag{3}
$$
$J$ 在此为谱值。取特征函数的相位原点时可在同一半圆连续选取。端点相位约定不影响以下只用相位差的证明。

令 $q(x)=\rho\ell-J/(\sqrt2\rho x)$。若 $\mathcal I_\ell\subset[1,4]$ 是 $q$ 同号、$W\le |q|\le2W$ 的一段，$W\ge1$，则
$$
      \|T_{\ell,\rho}\mathbf1_{\mathcal I_\ell}v\|^2
                     \le C\rho W^{-1}\|\mathbf1_{\mathcal I_\ell}v\|^2 .
                                                                    \tag{4}
$$
确实在 $T^*T$ 核内，对应 $x,x'$ 的 $u^2$ 在中间段因凹性有共同正下界，上界也一致。相位差的 $D$ 导数由 (3) 取模至少 $c W|x-x'|$，以后各阶至多 $C_l W|x-x'|$。分部两次得核界 $C\rho(1+W|x-x'|)^{-2}$，Schur 即给 (4)。对 $|q|\le1$ 直接用 Hilbert–Schmidt，亦有 $W=1$ 版。各段可作锐截断，未在 $x$ 上分部。

## 先求位于同一偏差范围的全部频率

固定 $N\ge2$ 二幂，$N\le|\ell|<2N$，$\ell\in A_i$。按 $|q|\le1$、$W\le |q|<2W$ 二幂及符号分解。在给定 $x$，每一份 $W$ 最多允许
$C'(1+W/\rho)^d$ 个 $\ell$。因此 (4) 对此份全部角频的输出直和给
$$
                  C(\rho/W)^{(1-d)/2}\|v\|                         \tag{5}
$$
的范数上盖，常数允许依赖 $\rho$ 的既定上界。这里对**输入**上的重叠计数，避免将单个角频最差的驻相代价乘以整角段长度。

当 $\rho N\ge16$，置 $W_0=\sqrt{\rho N}$。对 $|q|<W_0$ 不再逐份用 (4)。这段非空时有 $|J|/\rho\asymp\rho N$，且 $|q'|\ge c\rho N$，故输入区间长度至多 $C/W_0$。用 Hilbert–Schmidt 即得合计这段的 (5)，$W=W_0$。对更大的偏差取二幂求和。若 $\rho N<16$，直接从 $W=1$ 起求和。因此一格的输出范数至多
$$
         C\left(\frac{\rho}{\max(1,\sqrt{\rho N})}\right)^{(1-d)/2}
                                      \|v\| .
$$
估计对质量、自旋的每一联合谱值一致，故可积分回原输入。对 $\rho$ 先用三角不等式再用 (2) 的 Cauchy，平方权之和至多 $C N^{-(1-d)/2}$。故每份固定逼近的带输出范数至多 $C N^{-(1-d)/4}$。在角带上求和、再送 (2) 的逼近误差到零即得 (1)。

## 固定低角与弱零列

在 $|\ell|\le L$ 的固定有限角带中，$\rho$ 很小时每格的平凡 Hilbert–Schmidt 上盖 $C_L\sqrt\rho$ 可和。在 $\rho$ 有固定正下界时，$|J|$ 无界尾由 (4) 一致消失，因为 $|q|\gtrsim |J|$。在剩余紧段，(2) 的 $x$ 系数是对原列在 $k$ 上作固定光滑外收缩所得的内部值。为使此步不要求任意 $b$ 带的强传递，改用以下对偶论证。

在 $|\ell|\le L$、$|J|\le T$、$D\le H$ 上取任意单位测试并投到每一行。以上缩放的有限格、有限个 $f$ 下，输出角行到 $x$ 的伴随核是固定光滑振幅乘相位。因 $|\partial_x\Phi|$ 有界，其输出可在 $x$ 方向用统一有限秩逼近。具体按带内分割取各小段的平均值，误差用核的 $x$ 一次导数及区间 Poincaré 估计；振幅的支撑离 $u=0$ 有余量。系数可用光滑紧支波替代。连同 (2) 的 $u$ 截断，这使与原输入的配对化为有限份固定外波包张量 $M,|J|$ 有界的内部波，余项任意小。这里 (2) 的前置截断只取 $b$ 二幂格、$m\le C$ 及 $u$ 上有限秩算子，故伴随不会在 $x$ 上再引入快速振荡。所得测试全在 $R_{\rm c}$ 的像中，由[乘积 (1)](product.md#交换两个投影)与弱零列的内积趋零。这证明固定低角消失。也可直接用空间转动与本轴零旋转的小参数投影相乘的绝对连续性。

[radon]: ../../20261211-conformal-locality/disk/radon.md
[sparse]: ../../20261211-ising-kac-fold/generator/sparse.md
