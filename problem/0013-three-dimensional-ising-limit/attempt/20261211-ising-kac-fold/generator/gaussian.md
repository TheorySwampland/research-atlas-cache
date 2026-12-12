# 共同谱带的高斯质量窗与定量有限自旋逼近

Lacia，t16x。题定最近邻临界自由态增广网。采用[全角图 (1)–(6)](../mellin/whole.md)、12 [Casimir 分解 (1)–(5)][casimir]及各自候选前提。下文在实际切线上统一，去掉真空。谱的两个阶段按原稿的记号分别为总角 $m$、整数静止自旋 $j$。不限定二者。

## 正则化后的外变量测试

$\mathcal B_L$ 为全部方向二次光荷上谱不超过 $L$ 的交空间。光向标架取 $E=b+(k^2+M^2)/(4b)$，$\zeta=(2b)^{-1}$，$M$ 为内部质量，$\Lambda$ 为真长度。取 $b$ 离零的紧矩形 $K_0\subset(0,\infty)\times\mathbb R$，$\psi\in L^2(db\,dk/b)$ 支在 $K_0$，$\|\psi\|\le1$。对 $v\in\mathcal B_L$ 令
$$
       A_\psi v=e^{-M^2}\int \overline{\psi(b,k)}\,v(b,k)
                                              \frac{db\,dk}b .
$$
记 $\mathcal D_{R,N}=\operatorname{ran}\mathbf1_{\Lambda\le R}
\cap\operatorname{ran}\mathbf1_{|S|\le N}$，这里先不限制翻号奇偶。对每个 $u\ge0$，存在 $C,c>0$ 仅依赖 $K_0,L,u$ 及共同前提，使对每个 $N\ge1$ 有线性逼近 $A_{\psi,N}v\in\mathcal D_{2(N+1),N}$，
$$
 \boxed{\quad
 \|(1+\Lambda)^u(A_\psi v-A_{\psi,N}v)\|
     \le C e^{-c N\log(2+N)}\|v\|,\qquad
 \|A_{\psi,N}v\|\le C\|v\|.
       \quad}                                                       \tag{1}
$$
可在同一翻号扇区取逼近。下文用余弦逆像给长度支撑。只在 $M$ 上插一个余弦逆像紧支的 Gevrey 窗直接求全级数有问题，因为在固定 $b,k$ 处 $E$ 随 $M$ 二次增长，Taylor 绝对和可能有 $e^{CM}$ 的费用。

## 齐次次数与阶乘

沿用两份输入的 $d=\max(|m|,|j|)$、$l=|j-m|$、$n=|j+m|$、$F_{m,j}(E)$、$P_{m,j}(b,k)$、$A_{m,j}(M)$。特别在适配标架上 $v_{m,j}=P_{m,j}F_{m,j}(E)$。每个质量下按重数空间取范数，$\sum_{m,j}\int A_{m,j}(M)^2\,d\nu(M)$ 与 $\|v\|^2$ 只差外角常数，$\nu$ 为质量分解所用测度。

在每行做 12 稿 (4) 的 Jacobi 分解
$$
        F_{m,j}(E)=\sum_{H\ge d}\mathcal P_H^{ln}F_{m,j}(E).
$$
$\mathcal P_H^{ln}$ 是变量 $E/M$ 上权 $(1-x)^l(1+x)^n$ 的 $H-d$ 次分量。在光向标架中将 $P_{m,j}\mathcal P_H^{ln}F_{m,j}$ 按 $k^2=2E/\zeta-\zeta^{-2}-M^2$ 收成 $k$ 的至多一次式。对同一 $H,m$，取 $k^\epsilon\zeta^p E^q$ 的系数，按所有 $j$ 直和为 $w=w_{m,H,\epsilon,p,q}$。这里 $q\ge0$，$\epsilon=0,1$。所得项满足
$$
 \begin{gathered}
   |j|,|m|\le H,\qquad |p|\le H,\qquad q+p\le H,\qquad
                  H+p-q-\epsilon\ge0,\\
 \boxed{\quad
   \|w_j(M)\|\le \frac{C^{H+1}}{(2H)!}\,
           M^{H+p-q-\epsilon} e^{C\sqrt M} A_{m,j}(M) .
       \quad}                                                       \tag{2}
 \end{gathered}
$$
常数只需依赖 $L$。这里 $w$ 本身可只是逐质量的系数。若 $\chi$ 为偶窗，余弦逆像光滑支在 $[-R,R]$，且 $|\chi(M)|\le C_\chi e^{-c_\chi M^\beta}$、$1/2<\beta<1$，则
$$
                       \chi(M)w\in\mathcal D_{R,H}.                 \tag{3}
$$
这是 12 稿 (5) 后对固定 $H$ 的结论，取完所有 $j$ 的向量后使用，不能预先切下其中一行。

核对 (2)。四根公式中的 $2d$ 个根两两配，每对除以 $4b$，约去 $k^2$。每个单项 $k^\epsilon\zeta^p E^q M^a$ 的齐次次数 $q+\epsilon+a-p=1$，且 $q+p\le1$，$a\ge0$。乘法中约去两枚 $k$ 不增 $q+p$ 的上界。故总次数 $d$，$q+p\le d$，系数绝对和至多 $C^d$。另一因子的 Taylor 系数由全角稿 (6) 所用的最高项估计，在 $|E|=(s+1)^2$ 上取 Cauchy 界，得
$$
  \|[E^s]F_{m,j}\|
         \le \frac{C^{s+d+1}}{(2s)!(2d)!} e^{C\sqrt M}A_{m,j}(M).
$$
在 $E^s$ 上 $\mathcal P_H^{ln}$ 消去 $s<H-d$，其余输出是 $\sum_{r\le H-d}a_r M^{s-r} E^r$，$\sum |a_r|\le C^{s+d+1}$，见 12 稿 (3) 的多项式估计。这些估计中 $l+n=2d$，没有额外依赖 $m$ 的常数。因 $s\ge H-d$，抽出 $M^{s-(H-d)}$ 后的多项式与四根因子相乘，总次数 $H$，$q+p\le H$。剩余质量次数即 $H+p-q-\epsilon$，也给出 $|p|\le H$。按 $s$ 求和，用
$$
      (2s)!(2d)!\ge 2^{-2H}(2H)!\,(2(s-H+d))!
$$
即得 (2)。同一计算在各有限质量段和有界 $E$ 上给绝对收敛，故这里 Jacobi 重排仍等于原来的整函数。也可先在 12 稿 (4) 所用的盘内读，再用整性。

## 余弦逆像截断

取任一项的质量窗
$$
              \chi_{q,b,k}(M)=E^q e^{-M^2}.
$$
由 (2)、$E\le C(1+M)^2$ 及 $H+p+q-\epsilon\le2H$，有
$$
  \|k^\epsilon\zeta^p\chi_{q,b,k}(M)w\|
              \le \frac{C^{H+1}}{(H+1)^H}\|v_m\| .                 \tag{4}
$$
这里 $v_m$ 是总角 $m$ 分量，先最大化 $(1+M)^{2H}e^{-M^2+C\sqrt M}$ 再用阶乘。所有外参数都在 $K_0$ 中。

在 $\chi$ 的 Fourier 逆像上乘 $\theta(t/R)$ 得 $\chi_R$，$\theta$ 偶，在 $[-1,1]$ 为一，支在 $[-2,2]$，Gevrey 阶 $1/\beta\in(1,2)$。对 $R\ge1$ 有
$$
        |\chi(M)-\chi_R(M)|
           \le C^{q+1}q!\exp(-cR^2-cM^\beta).                       \tag{5}
$$
事实上 $\check\chi(t)$ 是整函数。在 $|\Im t|\le1$ 把实质量积分线沿虚方向移 $|\Re t|/4$，选使傅里叶指数衰减的方向。高斯给 $e^{-c|\Re t|^2-c|\Re M|^2}$，多项式至多 $C^q(1+|\Re t|^2+|\Re M|^2)^q$，故模至多 $C^{q+1}q!e^{-c|\Re t|^2}$。Cauchy 界给实轴 $n$ 阶导多付 $C^{n+1}n!$。乘 $1-\theta(t/R)$ 后，$n$ 阶导的一次范数至多 $C^{n+q+1}q!(n!)^{1/\beta}e^{-cR^2}$，积分分部取最优阶得 (5)。$\chi_R$ 因此可用 (3)。

用 (2) 及 $0\le H+p-q-\epsilon\le2H$，得
$$
  \|k^\epsilon\zeta^p(\chi-\chi_R)(M) w\|
        \le C\exp(C H\log(2+H)-cR^2)\|v_m\| .                       \tag{6}
$$
要点是 $M^\beta$ 吸收 $\sqrt M$，取 $M$ 上确界仅多付 $\exp(C H\log(2+H))$。所以 (6) 在 $\Lambda>2R$ 仍给未截项的上盖。又由 (3) 截后项在 $\Lambda\le2R$，故对 (6) 左端加 $(1+\Lambda)^u$ 后，右端只需增大 $C$、减小 $c$。证明是先在 $\Lambda\le2R$ 直接用 (6)，随后在 $2^{a+1}R<\Lambda\le2^{a+2}R$ 用 $2^a R$ 替代 $R$ 再求和。

## 对全角求和

每个 $H$ 只有多项式数目的 $m,\epsilon,p,q$，因为 $q\le2H$。对未截项用 (4) 于 $\Lambda\le2(H+1)$，其余用 (6) 的尾，得到 $(1+\Lambda)^u$ 图内按 $H$ 的绝对收敛和 $C e^{-cN\log(2+N)}$ 的 $H>N$ 尾。先取有限总角再取全角，普通空间中等于 $e^{-M^2}v(b,k)$，可先在 $M$ 紧段上用 (2) 后的整函数恒等式验证。此处只需外矩形上的二次收敛。对 $H\le N$ 全部改用 $R=N+1$ 的截窗，(6) 给出的总误差至多 $C\exp(CN\log(2+N)-c(N+1)^2)$，可吸收到上述尾界中。最后按 $\psi$ 积分只多付外矩形测度平方根。所有留下的项都在同一闭交空间，固定截窗在 $b,k$ 上的可测性也可由 $E^q$ 按 $M^2$ 有限展开看出。由 (3) 即得 (1)。

[casimir]: ../../20261212-ising-12-scale-flow/casimir.md
