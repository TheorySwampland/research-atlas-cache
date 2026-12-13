# 一排有界探测器的局部计数

Lacia，ising-max-02。用[移动切口 (1)–(3)](cutoff.md)、[探测器 (2)–(5)](detector.md)（bb529c0a）及各自的题定模型、换单位与候选前件。下列证明将整排的代价从入射总能量换成切口附近的能量。本页用有界局域元，对无界场的频带费用另计。

## 结论

用 $R\to\infty$，$a'=a,\ b'=R^2 b,\ k'=R k$，$u'=u,\ v'=v/R^2,\ y'=y/R$。$A$ 为原单位的局域收缩经时空 Schwartz 平移卷积，核的 Fourier 变换紧支且 $\Delta a\le-c<0$。定位在固定菱形，核可变，所用常数在共同间隙、支撑和指定半范数上盖下统一。$A_x$ 是沿横轴平移 $x$ 的算子，取 $I\Subset\mathbb R$ 一段，$\theta$ 非负光滑紧支，在 $I$ 的邻域恒一，至多一。写
$$
                    {\cal C}\xi=(A_x\xi)_{x\in RI}
                        \quad\text{于 }L^2(RI,dx;\mathcal H).
$$
取 $T=R^{3/2}$，$T'=C_2 T,\ d=C_3 R^{1/8-2}$，$C_2,C_3$ 为以下定位所需的固定大常数。$0\le l\le T$ 可变。$M,L$ 取切口稿 (2) 在 $T',d,l$ 的代数与自伴算子，使用换后单位的 $\theta$。有固定 $\ell_0>0$，对整数 $1\le k\le R^{1/8}$，若
$$
        \xi=B\Omega,\quad B\in M,\quad
        \|B\|\le e^{R^{1/2}},\quad
        \mathbf1_{L>k\ell_0}\xi=0 ,
$$
则任给固定 $p$，
$$
          \boxed{\qquad
               \|{\cal C}\xi\|\le C\sqrt k\,\|\xi\|
                                      + C_p R^{-p}\|\xi\|+e^{-R^{1/3}} .
                \qquad}                                             \tag{1}
$$
末项指数可放宽为任意固定逆幂。只有常数 $C_p$ 读 $p$ 所需的高阶半范数。此式不含 $a$ 的总上界。可另限于 $RI$ 的任意可测子集。

## 紧支化的两种精度

取 $r=R^{1/8}$。如探测器稿 (3)，先截测试至 $r$ 盒，再沿 $u$ 卷积紧支平台，现用 $n=\lceil R^{1/2}\rceil$。得有界元 $D_x$，定位在 $|u|\le C n,\ |v|\le Cr,\ |y-x|\le Cr$ 以内的小菱形并集。任取固定 $m$ 有
$$
 \begin{aligned}
        \|D_x-A_x\|&\le C_m R^{-m},\\
        \int_{\mathbb R}\|[D_x,D_0^*]\|\,dx&\le C,\\
        D_x&=D_x^-+D_x^{\rm err},\qquad
                  \|D_x^{\rm err}\|\le C e^{-c_0 n},
                  \qquad \operatorname{trans}_a D_x^-\le-c/2 .
 \end{aligned}                                                       \tag{2}
$$
对第二行，截后测试的固定阶 Schwartz 上盖一致。附加卷积核是固定 Schwartz 核乘上支在 $O(n)$ 的一致有界函数，故位置绝对矩一致。按类空分离切两份窗即得。第三行取附加平台的频率支撑原型在 $(-\infty,-3c/4)$；给卷积后的测试在 $-c/2$ 略左处作光滑分割。在丢弃部分附加乘子和固定阶导数指数小，所以逆核一次范数亦指数小。$D_x^-$ 无需局域。不能只以第一行的误差作 $k$ 次展开后与体积相乘。

## 对整串再作一次滤波

设 $W=D_{x_k}\cdots D_{x_1}$，均在 $RI$。由 (2)，$W$ 与总转移 $\le-kc/2$ 的有界元差至多 $C^k e^{-c_0 n}$。对 $W$ 沿共同 $u$ 平移卷积。要求乘子在 $(-\infty,-kc/2]$ 近似一，在非负轴指数小。可以把前一段改为 $[-C_4 k,-kc/2]$，因 (2) 第三行还可完全同样删掉过大负转移。采用探测器稿 (3) 的平台，变量取 $\lambda/k$，幂次 $\lceil kT\rceil$，保留所需频段的固定邻域。记结果 $\widetilde W$。滤波时间支在 $[-C_5T,C_5T]$，一次费用一致，
$$
 \|\widetilde W\|\le C^k,\qquad
 \|\widetilde W\Omega\|\le C^k e^{-c_5 k T},\qquad
 \|\widetilde W-W\|\le C^k e^{-c_6 n} .                             \tag{3}
$$
最后一式对转移紧的积用稍宽平顶将乘子误差截在该带上，逆核一次范数仍指数小。$\widetilde W\in M$，因为每次共同平移后所有因子均在 $M$，选 $C_2,C_3$ 充分大并用 $R^2/r\gg T$。无需将整个横向长排放进同一小菱形。

令 $Z=\widetilde W^*\widetilde W$。由 Tomita 公式
$$
   \| \Delta_M^{1/2} Z\xi\|
           =\|B^* Z\Omega\|\le e^{R^{1/2}} C^{2k} e^{-c_5 k T}.
$$
在 $\langle\xi,Z\xi\rangle$ 测试，第一槽的相反半幂至多花 $e^{\pi T'k\ell_0}$ 倍范数。取 $\pi C_2\ell_0<c_5/2$。于是由 (3)，记
$$
       d_j=\int_{(RI)^j}\|D_{x_j}\cdots D_{x_1}\xi\|^2
                                      \,dx_1\cdots dx_j ,
              \qquad d_0=\|\xi\|^2 .
$$
得
$$
                  d_k\le e^{-c_7 R^{1/2}}(d_0+1).                  \tag{4}
$$
这里 $k\log(C R)=o(R^{1/2})$，而 $\|\xi\|\le e^{R^{1/2}}$ 仅用于第一份 $e^{-c_5 kT/2}$ 的误差。

## 从末次计数回到一次

对任一向量 $v$，按 07 探测器稿 (2) 后交换中间两因子，用 (2) 的第二行，
$$
 \left\|\int_{RI}D_x^*D_x v\,dx\right\|^2
       \le C\int_{RI}\|D_xv\|^2dx+
                         \int_{(RI)^2}\|D_yD_xv\|^2dxdy .
$$
令 $v$ 取前 $j-1$ 次输出，对此前位置积分，两次 Cauchy 给
$d_j^2\le d_{j-1}(C d_j+d_{j+1})$。所以相邻比率每步至多下降 $C$。在 $d_0>0$ 时
$$
          d_1\le C k d_0 +d_0^{1-1/k}d_k^{1/k}.
$$
任一分母为零时可先在首次为零处停下。由 (4) 及 $k\le R^{1/8}$，最后一项至多 $C e^{-c R^{3/8}}(d_0+1)$。再用 (2) 第一行恢复原排，得到 (1)。
