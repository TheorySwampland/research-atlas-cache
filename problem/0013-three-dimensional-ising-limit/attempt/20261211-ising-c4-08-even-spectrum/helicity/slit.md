# 强对易情形的角边缘幂界

输入为[同号动量式 (1)](pair.md)的第一行、[径向表示](../radial.md)及[联合谱](joint.md)的情形。另要求 $C$ 与每个无量纲测度值 $\nu(E)$ 强对易。在 [联络型 (3)](../ward/connection.md) 中若 $A,C$ 强对易，这一点可从 $C^2\le A$ 及型对易推出。事实上 $\operatorname{Dom}\sqrt A$ 是 $C$ 的核（取有界联合谱窗），$\nu(g)$ 保持此域，故对易可延至 $\operatorname{Dom} C$，再用有界函数的单调类延至 Borel 集。$d=u_t(1)$ 不预设为零。定义 $\rho(E)=(d,\nu(E)d)$，则
$$
     \boxed{\qquad
      \rho(\{|y|>R\})\le C_p R^{-p}
                  \qquad\left(p<2+\frac2\pi\arccos\frac23\right).
          \qquad}                                                    \tag{1}
$$
右端阈值约 $2.53544$。同一结论对更小的 $p$ 给有限 $p$ 阶矩。无需对 $C$ 的谱作离散性假设。若只要求一般联络且不作联合谱分解，以下前半段直接给 $p<7/3$。

## 辅助长度波的真实位置尾

先得 $Z_1$ 的测度绝对尾
$$
                 \langle Z_1,\mu(\{|x|>R\}) Z_1\rangle
                               \le C R^{-3} \qquad(R>0).            \tag{2}
$$
这里 $x$ 是实际位置。记 $T(k)=I-\int e^{ikx}\mu(dx)$。由同号式取 $q=1+k,r=1$，$0<k<1$，
$$
       \langle Z_{1+k},T(k) Z_1\rangle
            =\frac{\pi D k^2}{4(1+k)(2+k)} .
$$
用[02 接触稿 (2)–(3)](../../20261211-ising-c4-02-entropy/contact.md)，
$\|\sqrt\kappa(Z_{1+k}-Z_1)\|=O(k)$，由其中的指数波对 $k$ 求导再乘一次长度即得。$|T(k)|\le k^2\kappa/2$，故以 $Z_1$ 换第一槽的误差是 $O(k^3)$。取实部并令 $k\downarrow0$，得 $\|\sqrt\kappa Z_1\|^2=\pi D/4$，且
$$
 0\le\int\left((kx)^2/2-1+\cos(kx)\right)
                         \langle Z_1,\mu(dx) Z_1\rangle\le C k^3 .
$$
被积因子在 $|kx|\ge1$ 有严格正下界，给出 $R\ge1$ 的 (2)。小 $R$ 用二阶矩。对 $Z_{-1}$ 由反射同样成立，也可用于它们的和与差。

## 传递的右边界

设 $B_R=\nu(\{|y|>R\})^{1/2}$。这是无量纲谱乘子，$\|B_R\|\le 1/R$。在 $\lambda=\sqrt\kappa$ 的一个长度带 $L<\lambda<2L$，$\mu$ 的位置为 $x=\lambda y$。由 (2) 及[02 接触稿 (3)](../../20261211-ising-c4-02-entropy/contact.md)的大长度指数尾，
$$
    \int_L^{2L}\|B_R Z_1(\lambda)\|^2d\lambda
               \le C\min((LR)^{-3},\, L^{-1} e^{-cL}) .
$$
对 $\sigma=\Re s>2$，乘 $\lambda^{s-1}$ 后积分，用 Cauchy 按二幂带求和，每带上界为
$C_\sigma\min(R^{-3/2} L^{\sigma-2},L^{\sigma-1}e^{-cL/2})$。
在 $L$ 为足够大常数倍的 $\log R$ 处分开，得当 $R\ge2$ 时
$$
   \left\|B_R\int_0^\infty\lambda^{s-1} Z_1(\lambda)\,d\lambda\right\|
                \le C_\sigma R^{-3/2}(1+\log R)^{\sigma-2}.
$$
取横反射偶部分，Mellin 积分为
$\sqrt{\pi/2}\,s\Gamma(s-1)u_t(s)$。理由是对 $V_t$ 的长度输入 $(r^{-1}+1)e^{-r}$ 应用[径向表示 (1)](../radial.md)，先用紧支输入，再对 $r^\sigma$ 乘权后在对数测度下作 Fourier 变换。该带的加权有界性由支撑比较逐层积分，或直接将任一 $\rho>1/2$ 的 Mellin 线写成输入输出两侧的加权对数乘子。两端绝对积分收敛，故逐点相等。奇部分用 $\Gamma(s)u_w(s)$。因此在 $\Re s>2$ 的任意紧片，
$$
               \|B_R u_j(s)\|\lesssim_\epsilon R^{-3/2+\epsilon},
                            \qquad j=t,w .                          \tag{3}
$$
不要求整个竖线上的一致常数。

## 狭缝延拓

在联合谱情形，令 $E_0=\mathbf1_{\{0\}}(C)$。由[联合谱 (3)](joint.md)和随后的极点排除，$E_0u_t(s)$ 在
$$
                          \mathbb C\setminus(-\infty,1/2]
$$
全纯。具体地，例外点 $\eta=3/2,c=0$ 给常数 $d$，其余只用 $0\le\eta\le1,\ c=0$ 的 Gamma 比值。可能极点都在所去半轴上，紧集上一致有界。$B_R$ 与 $E_0$ 交换，故 $H_R(s)=B_R E_0u_t(s)$ 在此域的任意紧片有 $O(R^{-1})$ 上盖，在 $\Re s>2$ 的任意紧片有 (3) 的上盖。又 $H_R(1)=B_Rd$。

取 $\sigma>2$，作变量代换
$$
      s=\sigma-(\sigma-1/2)\sin z,\qquad z=x+iy .
$$
固定 $0\le x\le L<\pi/2,\ |y|\le T$。整个矩形在所给域内，左边 $x=0$ 对应 $\Re s=\sigma$。点 $s=1$ 对应
$x_0=\arcsin((\sigma-1)/(\sigma-1/2))$，取 $x_0<L$。函数
$$
     w(x,y)=1-x/L-
         2\cos(\pi x/(3L))\frac{\cosh(\pi y/(3L))}{\cosh(\pi T/(3L))}
$$
调和，在左边至多一，其余三边至多零。对 $\log\|H_R(s)\|$ 用最大值原理（或对每枚单位向量的标量配对使用），得
$$
             \|B_R d\|\le C_{\epsilon,\sigma,L,T}
                            R^{-1-(1/2-\epsilon)w(x_0,0)} .
$$
依次把 $T$ 取得足够大，$L$ 逼近 $\pi/2$，$\sigma$ 逼近 $2$，$w(x_0,0)$ 可任意接近 $2\arccos(2/3)/\pi$。平方即得 (1)，每个所取矩形都固定后再令 $R$ 增长。

没有联合谱时同样对 $B_R u_t$ 在有限矩形 $1/2+\delta\le\Re s\le 2+\delta,\ |\Im s|\le T$ 取两边上盖。此时 $s=1$ 对右边的调和测度可以任意逼近 $1/3$，故阈值为 $7/3$。

## 低谱只有有限个值时

若 $E_0u_t$ 所见 $\eta$ 只有有限个值，则 $\rho(\{|y|>R\})=O(R^{-3})$。确实角投影后的 $Z_1$ 偶部分仅在这些谱向量的有限维张成中，且其本质值的线性张成含 $d$，因为 Mellin 变换经解析延拓在 $s=1$ 取到 $d$。因此 $d$ 等于正半轴紧支测试下这些值的有限个积分的线性组合。改用同一紧片上的有界窗口积分，按 (2) 和 $E_0$ 与 $B_R$ 交换，得 $\|B_R d\|=O(R^{-3/2})$。

**范围。** 只有第一节的 (2) 采用实际横位置尾。它不能直接当成 $d$ 对无量纲位置的三阶尾。狭缝步骤就是两者之间的换算。
