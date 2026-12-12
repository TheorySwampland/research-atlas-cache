# 磁荷分配与实际振幅损失

使用[能量分配 (1)–(5)](loss.md)、t13w [三次容量 (1)](../../../20261211-scale-rigidity/capacity/continuum.md)、10 端[空球中的一包 (3)–(4)](../../../20261211-ising-c4-10-replica-coupling/tilt/packet.md)和[实轴几何速度 (5)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md)等候选输入。本页没有尺度律前提。固定任一实际切线及其任意正单位。正窗 $f$ 取非负有界紧支面密度，$q=Q_X$ 为远端磁荷，$s_f$ 是 $Dq(f)$ 的密度，$H(f)=q(f)-Dq(f)[f]$，$K$ 为零场径向二点。

## 给各个部分分配磁荷

称非负测度 $\mu$ 为 $f$ 的一份分配，若对所有 Borel 集 $A$ 有
$$
       \mu(\mathbb R^2)=q(f),\qquad
       \mu(A)\le q(f\mathbf1_A).                                    \tag{1}
$$
例如 $\nu_f(dx)=f(x)\int_0^1s_{u f}(x)\,du\,d^2x$ 满足 (1)，由 GHS。也可把有限多份子源逐份加入，对每份积分它在该背景下的导数。把任一集合外的背景撤下，GHS 使该集合所获总量至多为其自身磁荷，故这种次序也给 (1)。任何分配都满足
$$
        f\ge\mu\ge\omega_f,\qquad
        \omega_f(dx)=f(x)s_f(x)\,d^2x .
$$
第一式用 $q(f\mathbf1_A)\le\int_A f$。第二式用
$\mu(A)\ge q(f)-q(f\mathbf1_{A^c})\ge Dq(f)[f\mathbf1_A]$。只比较测度时 $f$ 表 $f(x)\,d^2x$。

对非负测度 $a$，用[三次直径能量](loss.md#一阶权的能量)的记号
$$
   V_a(x)=\iint K(\operatorname{diam}(x,y,z))\,a(dy)a(dz),\qquad
   E_3(a)=\int V_a\,da .
$$
凡满足 (1) 后一项的非负测度 $\rho$，即使总量不等于 $q(f)$，都有
$$
   \boxed{\qquad
       \rho\{V_a>u\}\le C u^{-3/2}E_3(a),\quad u>0,
        \qquad E_3(\rho)\le C|\rho| .
          \qquad}                                                   \tag{2}
$$
第一式只需 $a$ 无原子、能量有限。取 $A=\{V_a>u\}$。按三次容量，可取 $\eta\le f\mathbf1_A$ 满足 $|\eta|\ge c q(f\mathbf1_A)$、$E_3(\eta)\le |\eta|$。于是由[混合型 (3)](loss.md#混合能量与强度积分)
$$
      u|\eta|\le E_3(\eta,a,a)\le C|\eta|^{1/3} E_3(a)^{2/3}.
$$
这给首式。用 $a=\rho$，由 $\rho\le f$ 知 $E_3(\rho)$ 有限。在 $u\le L$ 用 $|\rho|$，在 $u>L$ 用首式，得
$$
      E_3(\rho)\le L|\rho|+C L^{-1/2}E_3(\rho).
$$
选 $L$ 足够大，得次式。

## 全平面的势比较

置
$$
       U_f(x)=\sum_{j\in\mathbb Z}K(2^j)
                        q(f\mathbf1_{B(x,2^j)})^2 .
$$
对每份分配 $\mu$ 有
$$
       \boxed{\quad
          1-s_f(x)\asymp\min(1,U_f(x))\asymp\min(1,V_\mu(x))
                 \qquad\text{几乎处处} .
              \quad}                                                \tag{3}
$$
首项已见[能量分配 (4)](loss.md#尚弱的点)。由直径分档和 (1) 直接有 $V_\mu\le C U_f$。说明另一侧如何容许 $s_f$ 极小。

固定 $x$，写 $a_j$ 为 $U_f(x)$ 第 $j$ 项，取统一小 $\epsilon>0$。若 $U_f(x)>\epsilon$，取最大的 $j$ 使 $\sum_{k\ge j}a_k>\epsilon$。否则取 $j=-\infty$。对每个 $k\ge j$，写
$$
        C_k=f\mathbf1_{B(x,L2^k)^c},\qquad
        h_k=f\mathbf1_{B(x,2^k)}
$$
其中 $L$ 固定足够大。则 $U_{C_k}(x)\le\epsilon$，因为保留的项只在 $k$ 以上。由环带上盖 $s_{C_k}(x)\ge1/2$。这里 $C_k$ 是按 $x$ 选定的，中心周围有空球。可在空球内对邻近中心先用几乎处处的上盖，邻近中心的 $U_{C_k}$ 只需多用固定倍数，最后用空球内响应的连续性。将 $\epsilon$ 预先缩小即可。

用 (1) 及[一包在空球的下盖](../../../20261211-ising-c4-10-replica-coupling/tilt/packet.md#分子分母的估计)，得
$$
   \mu(B(x,L2^k))\ge q(f)-q(C_k)
     \ge q(C_k+h_k)-q(C_k)
     \ge c s_{C_k}(x)q(h_k)\ge c' q(h_k).
$$
该一包估计只需空球投影和紧支的一份正权，亦见[弱点稿 (5)](loss.md#尚弱的点)。据此
$$
       \min(\epsilon,U_f(x))
           \le\sum_{k\ge j}a_k
           \le C\sum_k K(2^k)\mu(B(x,L2^k))^2
           \le C_L V_\mu(x).
$$
末步将 $y,z$ 固定后对更大半径用滑动幂求和。这给 (3)。

## 振幅损失

对每份 (1)，一致有
$$
    \boxed{\quad
        H(f)\asymp E_3(\mu)
             \asymp\int\min(1,U_f)\,d\mu
             \asymp\int(1-s_f)\,d\mu .
          \quad}                                                    \tag{4}
$$
确实 $e=\mu-\omega_f\ge0$ 满足 (2)，$|e|=H(f)$。由[一阶权的能量 (1)](loss.md#一阶权的能量)，$E_3(\omega_f)\le C H(f)$。对和 $\mu=e+\omega_f$ 用混合型，得 $E_3(\mu)\le C H(f)$。反向用 $\mu\le f$、(3) 和 $\mu$ 绝对连续，
$$
        H(f)=\int (d\mu-s_f f\,d^2x)
                     \le\int(1-s_f)\,d\mu
                     \le C E_3(\mu).
$$
这也给所有中间比较。强场时，(4) 内的 $\mu$ 仍是总量恰好 $q(f)$ 的分配。直接把 $\mu$ 换回 $f$ 没有统一上盖。

一个局部后果为，固定 $\delta>0$，对任何两份非负窗 $h,f$，
$$
      \boxed{\qquad q(f\mathbf1_{\{U_h>\delta\}})
                                    \le C_\delta H(h).\qquad}       \tag{5}
$$
在 (3) 的证明下界用 $h$ 的任一分配 $\mu_h$，有 $V_{\mu_h}\ge c_\delta$ 于该点集上。以 $f$ 限制到该集合后的任一分配作 $\rho$，套 (2)、(4) 即得。这里两窗无需点态可比。若用无限剂量极限，(5) 也控制该点集上有限紧支面窗的饱和磁荷之上确界。仅按面密度取上确界时，不宣称零面积的附加硬钉也在此集合内。
