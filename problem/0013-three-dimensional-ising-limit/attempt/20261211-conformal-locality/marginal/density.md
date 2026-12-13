# 低自旋的一次取样与两次取样之差

Lacia。沿用[调制相位 (1) 及末节](envelope.md)、[二次权 (1)](square.md)和[小角投影 (1)](offaxis.md)的模型与候选前提。记
$$
       u=J_X[(m^2+z)^{-j}],\qquad
       \widehat m(k)=\|G(e^{ikx})u\|^2
           = E\iint e^{ik(x-y)}dp(x)dp(y),
          \quad E F=\langle u,Fu\rangle .
$$
$m$ 为同一位置概率独立取样之差的平均分布，不归一。$\Pi_N$ 是 $|S|\le N$ 投影，$N$ 固定，$\lambda_*=\delta_-/(2+\delta_-)$。以下提到 $m$ 在零点无原子时，须采用 02 [无原子 (1)][atom]及[扇区说明][scope]在磁奇部的前提。其余结论不用它。

## 密度

有以下两个断言，常数在所有题定切线上一致。

1. 向量测度 $\Pi_N\mu(dx)u$ 在全轴有密度 $D_{X,N}(x)$，在 $x\ne0$ 上有 $2j-2$ 阶连续导数。对 $0<d<\lambda_*/2$，
   $$
        \|\partial_x^l D_{X,N}(x)\|
                \lesssim_{N,l,d} |x|^{-1-l+d},
                 \qquad 0<|x|\le1,\qquad 0\le l\le 2j-2 .          \tag{1}
   $$
   此处在全部质量、全部重数的普通范数中读取密度，在有限段为 Bochner 积分。整轴等式可先按有限段穷尽。
2. $m$ 在穿孔实轴有 $2j-2$ 阶连续密度，满足
   $$
         |\partial_x^l m(x)|\lesssim_{\epsilon,l}|x|^{-1-l-\epsilon},
              \qquad 0<|x|\le1,\quad 0\le l\le 2j-2.              \tag{2}
   $$
   对任意 $0<a<1$，下述两个上盖等价，允许二者同时在给定的切线族上一致，
   $$
   \boxed{\begin{aligned}
        m([-t,t])&\lesssim_\epsilon t^{a-\epsilon}
                                   &&(0<t\le1,\ \forall\epsilon>0),\\
        \|G(e^{iqx})u\|^2&\lesssim_\epsilon |q|^{-a+\epsilon}
                                   &&(|q|\ge1,\ \forall\epsilon>0).
   \end{aligned}}                                                   \tag{3}
   $$
   未得到 (3) 中任何特定正指数。特别 (2) 本身不能去掉零点的集中。

## 二幂段计算

在一段 $k=qt,\ 1/2\le t\le2$ 中，取 $2j-1<\nu<2j-\delta_+$。按调制相位稿 (1) 及误差阶，每个 $\epsilon'>0$ 下，
$\widehat m(qt)$ 有一致误差 $O(q^{-\nu})$ 的光滑近似，近似函数的 $r$ 阶 $t$ 导数至多 $C_r q^{r\epsilon'}$，因为两份 $\exp(-2iS\arctan(k/M))$ 在范数中恰消。$\Pi_N G(e^{ikx})u$ 在 $k=qt$ 时亦同，乘回相位的每个对数导数在有限自旋上有界。负轴由横反射给出。小角投影稿取 $|B_k|\le N/|k|$，选 $|k|^{-1+\epsilon'}$ 作略宽的角窗，配二次权稿第一式得
$$
       \|\Pi_N G(e^{ikx})u\|\lesssim_{N,d'} |k|^{-d'}
                              \qquad(0<d'<\lambda_*/2).
$$
因此向量版本近似的零阶上盖可取 $q^{-d'}$，标量 $\widehat m$ 用常数界。

对两种量作 Fourier 逆变换，按 $q$ 的二幂段使用紧支光滑分割。误差的 $l$ 阶位置导数只花 $q^{1+l-\nu}$，绝对可和。主项的相应段按普通积分和 $r$ 次分部，上盖为
$$
          C_{r,l} q^{1+l}
               \min\{q^{-d'},(|x|q^{1-\epsilon'})^{-r}\} .
$$
标量取 $d'=0$。在 $q=|x|^{-1-\sigma}$ 分开两端，先取 $d'>d$（向量版）和充分小的 $\sigma$，再取更小的 $\epsilon'$ 并增大 $r$ 即得 (1)、(2)，也得离零的内紧一致收敛。低频普通积分给任意固定阶连续导数。对 (1)，$\|\mu(B)u\|^2\le E p(B)$ 在 $B=[-t,t]$ 趋零，故全轴没有遗留点质量。这份向量测度的密度没有将每份条件概率 $p$ 本身改为绝对连续。

## 一段平均与单值

由 (3) 的第二行，以 Gaussian 权在频率上积分，经正 Fourier 核给第一行。反向时，仍用 Gaussian，
$$
          \int_{1/2}^2\widehat m(qt)dt
                   \lesssim \int e^{-c q^2s^2}dm(s)
                   \lesssim_\epsilon q^{-a+\epsilon}.
$$
第一步使用整份 $\widehat m\ge0$。取 $\psi$ 光滑紧支，积分一，前 $r-1$ 个正阶矩为零。对 $t=1$ 处用宽度 $q^{-\sigma}$ 的 $\psi$ 积分，绝对值至多 $C q^{-a+\epsilon+\sigma}$。与单点值的差按上述近似和 Taylor 公式至多
$$
                    C_r q^{-(\sigma-\epsilon')r}+Cq^{-\nu} .
$$
令 $\sigma$ 任意小，$\epsilon'<\sigma$，$r$ 足够大即得 (3)。未将某个有界密度假设自动添加到两次取样的分布上。

[atom]: ../../20261211-ising-c4-02-entropy/infinite/atom.md
[scope]: ../../20261211-ising-c4-02-entropy/infinite/scope.md
