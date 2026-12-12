# 等距波形的全频率迹响应

沿用[等距弯曲 (1)–(2)](bend.md)、[射线交换 (1)、(5)](ray.md)和[三个法向矩 (1)–(2)](mellin.md)的前提。双法向通量在水平真面，另一枚迹点高度 $t>0$。先固定实际切线 $X$。令 $n$ 是水平单位方向，$k>0$。对每个 $\varphi\in[0,2\pi]$，取弯曲角速度 $h(s)=\sqrt2\cos(ks+\varphi)$。将该波形的二阶响应权对 $\varphi$ 作均匀平均，得到
$$
       w_k(z)=(n\cdot z)^2-
                       \frac{2(1-\cos(k n\cdot z))}{k^2}\ge0 .
$$
这里 $z$ 是两水平位置之差。令
$$
             F_X(k,t)=\int w_k(z)B_X(t,|z|)\,d^2z ,
$$
其中 $B_X$ 是[全高度稿](moment.md)的核。它可以用开支撑截断后的 $\mathscr C$ 直接计算。这里 $\mathscr C$ 使用完整真面，故不能仅用[弯曲稿](bend.md)中条件到固定片的 $S_K$ 替换。

## 两端与同一条曲线

用 $V_t(0)$ 表[动量稿 (3)](momentum.md)的零动量应力迹向量、$D(k n)$ 表[射线稿](ray.md)的零高度曲线，$c_X$ 为[低动量系数](smooth.md)。有
$$
 \boxed{\begin{aligned}
   F_X(k,t)&=-2\langle D(k n),V_t(0)\rangle,\\
   t^3 F_X(k,t)
     &=2c_{\sigma_{\log t}X}(kt)^2+O((kt)^{2+\delta})\quad (kt\le1),\\
   F_X(k,t)
     &=-2\pi\int_t^\infty(r-t)r b_X(r)\,dr
                           +O(t^{-3}(kt)^{-\epsilon})\quad(kt\ge1).
 \end{aligned}}                                                     \tag{1}
$$
两个误差一致于 $X$。若该切线没有尺度律，末行的主项在任一正高度严格负。若 Comparator C 失败，以[单迹稿 (1)](weight.md)的同一份 $\mu$ 平均，有实函数 $\Phi$ 满足
$$
 \boxed{\begin{aligned}
     \int F_X(k,t)\,d\mu(X)&=t^{-3}\Phi(kt),\\
       \Phi(s)&=2\bar c\,s^2+O(s^{2+\delta})\qquad (0<s\le1),\\
       \Phi(s)&=-\frac\pi6+O(s^{-\epsilon})\qquad(s\ge1),\\
        \int_0^\infty \Phi(s)\,\frac{ds}{s^2}
             &=-2\bar\ell(1)=\frac{4\pi}{9}a_1 .
 \end{aligned}}                                                     \tag{2}
$$
特别，全频率中每个独立权都来自等距几何，且对磁矩与带交替符号的连接矩的二阶响应非负。式 (1) 末行对应应力迹的配对，尚无把磁矩的符号传给此配对的理由。

## 计算

[弯曲稿](bend.md)的 $w_{n,h}$ 第一项对相位平均给 $(n\cdot z)^2$。第二项给
$$
             \left|\int_0^{n\cdot z} e^{iks}\,ds\right|^2
                              =2(1-\cos(k n\cdot z))/k^2.
$$
按 $w_k(z)\le (n\cdot z)^2$ 及[全高度稿 (3)](moment.md)，$F_X$ 的积分绝对收敛。具体，对支撑紧且积分为一的平滑 $a$，取 $w(x,y)=a(x)w_k(y-x)$。给 $w$ 加上 $|y-x|$ 的内外平滑截断得到 $w_{\lambda,R}$，则
$$
 F_X(k,t)=\lim_{\lambda\downarrow0,\ R\to\infty}
       \int_{\mathbb R^2} E[\mathscr C(w_{\lambda,R})\Theta(u,t)]\,d^2u .
$$
这是[全高度稿的条件双点式](moment.md)及上述绝对积分直接给出的。这里只用一次面积归一权，不需给整张面上的无限体积曲率密度定义二次极限。

因为 $k^2w_k(z)/2$ 是[射线稿](ray.md)的 $R_{kn}(z)$ 的实部，所以该稿 (5) 给 (1) 首式。按相似换元有 $F_X(k,t)=t^{-3}F_{\sigma_{\log t}X}(kt,1)$，故[单层稿 (6)](smooth.md)给第二行。由[全高度稿交换式](moment.md)及径向性，
$$
        \int (n\cdot z)^2 B_X(t,|z|)\,d^2z
                              =-2\pi\int_t^\infty(r-t)r b_X(r)\,dr .
$$
在 $t=1,k\ge1$，剩余一项的绝对值由下式上盖，
$$
       C\int_0^1\min(d^2,k^{-2})d^{-3+\epsilon}\,dd
                 + C k^{-2}\int_1^\infty d^{-7/2}\,dd
                                      \le C' k^{-\epsilon}.
$$
此处 $0<\epsilon<1$，按[全高度稿 (3)](moment.md)取值。一般 $t$ 作换元，证 (1)。

在 $\mu$ 下，上述单位高度的所有上盖包括低频余项都能提出可积因子 $d_*(X)$，见[三个法向矩稿](mellin.md)。按不变性取 $\Phi(s)=\int F_X(s,1)\,d\mu(X)$。由 $\int b_X(r)\,d\mu(X)=r^{-6}$ 得高频常数。按[同稿 (5)](mellin.md)或[单点能量稿 (1)](gram.md)，在 $\mu$ 下对 $F_X(1,t)$ 先乘 $t$ 再积全部高度，得到 $-2\bar\ell(1)$。换序由这两端上盖保证，代入 (1) 第一行的尺度换算即得 (2) 末式。

## 任意方向角速度的谱平均

另取实光滑周期函数 $h(s)=\sum_{j\in\mathbb Z}h_j e^{ijk s}$，以均匀平移其相位的方式平均弯曲二阶权。则得到 $\sum_{j\ne0}|h_j|^2w_{|j|k}(z)$。常数项是刚体转动，相互抵消。故在 (2) 的平均下，这份复合弯曲的响应是
$$
               t^{-3}\sum_{j\ne0}|h_j|^2 \Phi(|j| k t).
$$
绝对积分由 $\sum_j|h_j|^2<\infty$ 以及每个 $w$ 均不超过 $|z|^2$ 得到。只用这种相位平均不能从振荡项相消逼出额外的负频权。
