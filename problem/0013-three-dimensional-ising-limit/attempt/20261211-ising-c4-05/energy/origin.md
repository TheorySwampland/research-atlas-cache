# 真面原点的高频梯度与横向位置

**ising-05 第三批，Lacia，2026-12-12 UTC，条件证明。** 采用[实预解窗 (1)–(7)](resolvent.md)、[径向稳定 (1)–(5)](radial.md)、[单磁角频率弱极限 (1)–(5)](../boost/spin.md)及其候选前提。在每条实际磁切线单独作。$A,\mathbf P$ 是物理时间能量和面平移动量，$\mathsf M^2=A^2-|\mathbf P|^2$ 是质量平方。用 $p=(n,k)$，面位置写作 $z=(x,-y)$，使物理平移相位为 $e^{ip\cdot z}$。所有半径均为通常欧氏半径。

## 一枚原点磁窗

取任意 Schwartz 函数 $\chi(p)$，$g_{R,\chi}$ 为满足
$$
                \int g_{R,\chi}(z)e^{ip\cdot z}\,d^2z
                           =R^{-1}\chi(p/R)
$$
的面窗。记 $\xi$ 为真面，$M$ 为其二次标记。令
$$
      u_{R,\chi,q}=(\mathsf M^2+q)^{-1}\xi(g_{R,\chi}),\qquad q>0.
$$
真面梯度的各位置按平移搬回单点空间 $\mathcal H_0$ 后记为 $H_{R,\chi,q}(z)$。其酉 Fourier 变换按[单磁角分解 (3)](../boost/spin.md)为
$$
    \widehat H_{R,\chi,q}(p)
       = R^{-1}\chi(p/R) W(p) f_q,\qquad f_q(m)=\frac1{m^2+q}.
                                                                    \tag{1}
$$
确实 $\xi(g_{R,\chi})$ 在物理二次空间中，乘预解因子后的能量由 $f_q\in L^2(\rho_X)$ 保证。记
$$
    \sigma_q(dt)=\langle J_X f_q,\mu(dt)J_X f_q\rangle,\qquad
               e^\perp(v)=\frac{(-v_2,v_1)}{|v|}\quad(v\ne0).
$$
$\mu$ 是去掉横向中心后的内部概率，$\sigma_q$ 是有限偶测度，质量为 $\|f_q\|^2$。偶性也直接来自标架的横反射和角频率弱极限。

对任意两枚固定 $\chi,\eta$ 和连续的 $|G(z)|\le C(1+|z|^2)$，
$$
 \boxed{\begin{aligned}
    &\lim_{R\to\infty}\int
              G(z)\langle H_{R,\chi,q}(z),H_{R,\eta,q}(z)\rangle\,d^2z\\
    &\qquad=\int_{\mathbb R^2}\overline{\chi(v)}\eta(v)\,d^2v
                     \int_{\mathbb R}G(t e^\perp(v))\,\sigma_q(dt).
 \end{aligned}}                                                     \tag{2}
$$
式中右侧按 $v$ 外积分理解。即每个非零频率方向对应一条过原点的横向直线。角矩同时有
$$
        \lim_{R\to\infty}R^{-2}
              \int \left\|z\cdot\nabla_z H_{R,\chi,q}(z)\right\|^2\,d^2z
                              =0 .                                   \tag{3}
$$
这是搬回 $\mathcal H_0$ 后的普通位置分布导数，不对固定真面记录下的随机梯度求空间导数。

## 有界窗与相空间方向

先假设 $\chi,\eta$ 光滑紧支，支撑都远离零。取 $G=e^{i h\cdot z}$，在 (1) 的第二槽中将 $p$ 换为 $p+h$。改变量 $p=R v$，以 $s=|v|,\ \omega=v/|v|$，$r=Rs$，$r'=|p+h|$，$\theta=\arg(p+h)-\arg p$ 记极坐标的变化。包络 $\eta(v+h/R)$ 换为 $\eta(v)$ 费用 $o(1)$，因为标架等距。将第二槽的 $W_{r'}f_q$ 换为 $W_r f_q$ 也只需 $o(1)$。注意 $r'-r$ 随 $s,\omega$ 变化，可直接用
$$
     \|W_{r'}f_q-W_r f_q\|^2
          \le |h|\int_{r-|h|}^{r+|h|}
                     \|(\partial_b W_b f_q)\|^2\,db
$$
沿紧支的 $s$ 积分，再用[径向稿 (1)](radial.md)。这一步不依赖固定移量的一致性是否足够处理可变移量。

由旋转标架，剩余内积为
$$
          \sum_j e^{ij\theta}\|\Pi_j W_{Rs} f_q\|^2,\qquad
                  \theta=\frac{h\cdot e^\perp(v)}{Rs}+O_h(R^{-2}) .
$$
按[实预解角矩](resolvent.md)在正紧支段上的统一二阶上盖，替换指数总误差为 $O_h(1/R)$。再按[单磁角频率 (1)](../boost/spin.md)，在每个固定 $\omega$ 上对 $s$ 的紧支平滑权取极限，允许有号复权，得到 (2) 的右侧。对角度用共同有限质量支配。$\chi=\eta$ 时由特征函数唯一性和连续性定理，得有限测度的弱收敛。极化给一般两槽。由 Plancherel 和等距，还可在这一步对包络取任意面积二次范数逼近。

## 二阶矩直接收敛

令 $\mathcal J=\sum_j j\Pi_j$。在半径的任意正紧支段，
$$
  \begin{aligned}
   \partial_r(W(p)f_q)&=\mathcal R_{\arg p}(\partial_r W_r f_q),\\
   \partial_{\arg p}(W(p)f_q)&=i\mathcal R_{\arg p}\mathcal J W_r f_q.
  \end{aligned}
$$
等号为局部二次弱导数，由径向稿与角频率稿。故对 $\chi$ 支在上述频带，
$$
  \begin{split}
    \int |z|^2\|H_{R,\chi,q}\|^2d^2z
      &=\int_{\mathbb R^2}|\chi(v)|^2
         \left(\|\partial_r W_r f_q\|^2+
                   r^{-2}\|\mathcal J W_r f_q\|^2\right)_{r=R|v|}\,d^2v+o(1)\\
      &\longrightarrow
          \|\chi\|_2^2 \int t^2\,\sigma_q(dt).
  \end{split}                                                       \tag{4}
$$
第一行是 Plancherel。求导包络多付 $R^{-1}$，其余导数有统一二次上盖。第二行分别用径向稳定和实预解角矩，对 $s$ 的权是 $s\int|\chi(s\omega)|^2d\omega$。弱收敛加上二阶矩收敛给二次权的一致可积性。因而 (2) 对二次增长窗成立。$z\cdot\nabla_z$ 在动量上为 $-2-r\partial_r$，用相同计算和径向稳定得 (3)。

## 补上零频和无穷端

对于正则质量窗 $f_d$，[全纯延拓稿 (5)](holomorphic.md)的证明已给
$\int_{|p|\le1}\|\nabla_p W(p)f_d\|^2\,d^2p\le C_d$，用一枚在单位盘为一的截断。对 $f_q$ 使用[实预解 (4)](resolvent.md)的二幂分解。其第一项是固定的偶 Schwartz 质量窗，故也有此界。第 $L$ 档改用 $p'=p/L$ 后，空间梯度与面积的缩放在二次范数中抵消，剩下上盖 $C L^{-5/2}g_X(1/L)$。因此在整个单位盘用一阶 Sobolev 收敛可得
$$
   \int_{|p|\le1}\|\nabla_p W(p) f_q\|^2\,d^2p\le C_q .
$$
这里包含原点，不依赖于无穿孔延拓的选取。对 $B\ge1$ 有
$$
   \int_{B\le|p|\le2B}\|\nabla_p W(p) f_q\|^2\,d^2p\le C_q B^2
$$
由径向和角向在同一固定倍段上的一致上盖。因而在 (4) 首行的右端，$|v|\le\eta$ 的费用至多 $C(\eta^2+R^{-2})\|\chi\|_\infty^2$，$|v|\ge D\ge1$ 则按 $\chi$ 的迅降舍去。包络导数直接在全空间支付 $R^{-1}\|\nabla\chi\|_2$。对 (3) 的主项还多 $|v|^2$，同样可去两端。这完成任意 Schwartz 窗的证明。

## 比较所需的一个正磁窗

取 $\chi(v)=\pi^{-1/2}e^{-|v|^2/2}$，即
$$
         g_{R,\chi}(z)=\frac{R}{2\pi^{3/2}}\,e^{-R^2|z|^2/2} .
$$
$\|\chi\|_2=1$。于是[单窗判据 (2)](resolvent.md)只需
$$
  \boxed{\quad
    \lim_{R\to\infty}
        E_\pi\!\int |z|^2
           \left|D_z\Big[(\mathsf M^2+1)^{-1}\xi(g_{R,\chi})\Big]\right|^2
                                                       M(dz)
          \ \ge\ \int \frac{4m^2}{(1+m^2)^4}\,d\rho_X(m).
   \quad}                                                          \tag{5}
$$
左端极限存在。真实梯度中 $\xi(g_{R,\chi})$ 是非负测试的线性磁窗，但 $\mathsf M^2$ 中减去了空间动量平方。尚不能断言所取质量预解算子在真面概率空间保正。$q=1$ 是固定质量单位，和 $R$ 一同伸缩它会改变此判据。
