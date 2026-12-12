# 一枚磁点的圆盘系数和对数下界

本端 ising-c2-08，Lacia。模型与上游同[向量内函数](inner.md)及[全开条带](strip.md)。另用 02 [竖线的线性下界 (2)](../../20261211-ising-c4-02-entropy/glide/average.md#结果)的同一份非固定回归测度 $m_*$。本页的圆盘是半平面参数的 Cayley 坐标，系数全在原磁切线的 Hilbert 空间。比较 02 [参考长度的 Mellin 对数下界 (1)](../../20261211-ising-c4-02-entropy/mellin.md)，这里不采用磁权概率，且把低频到高频的累计读数与相邻项的抵消分开。

## 结论

取 $8uv=1$，令
$$
   z(w)=i\frac{1-w}{1+w},\qquad
   U_X(w)=S_X(z(w))=\sum_{n\ge0}u_{n,X}w^n
                   \qquad(|w|<1)
$$
其中 $S_X$ 为[半平面稿 (3)](inner.md#半平面的内函数)。对单条切线，
$$
 \boxed{\qquad
        u_{1,X}=0\quad\Longleftrightarrow\quad
             X\text{ 是整场伸缩固定点}.
 \qquad}                                                            \tag{1}
$$

若完整 C 失败，按 02 取 $m_*$。对 $n\ge1$ 记 $a_n=\int\|u_{n,X}\|^2\,dm_*$。则 $a_1>0$，且存在 $c,\eta>0$ 使
$$
 \boxed{\begin{aligned}
       \sum_{n>N}a_n&\le C N^{-\eta},\\
       \sum_{n=1}^{N} n a_n&\ge c\log N
                                     &&(N\text{ 充分大}),\\
       \sum_{n\ge2} n\int\|u_{n,X}+u_{n-1,X}\|^2\,dm_*&<\infty .
 \end{aligned}}                                                       \tag{2}
$$
其中第二行是普通部分和，未包含更高频的平滑尾。第三行的号来自圆盘上唯一没有直接实边延拓的点 $w=-1$。对单条切线 $\sum_{n\ge0}\|u_{n,X}\|^2=1$，在总质量无穷时不把常数项积分。若只求在处处无固定点的非空紧不变集中导出矛盾，可把 $m_*$ 取为任一支在该集上的不变概率，02 的线性下界用有限测度分支。

## 一阶系数在实际空间的表达

设 $\mathcal O(w)=O_X(z(w))$ 是半平面稿的外函数经换元所得。令 $t=u/(4b)$，$v_t=J_X[e^{-tm^2}]$，$g_t=tH v_t+h v_t/(4t)$。在各固定光向动量 $b>0$ 及横动量 $k$ 的表示中，
$$
 \begin{aligned}
   U_X(w)
       &=\frac{\sqrt{2/(1+w)}}{\mathcal O(w)}
          e^{-bv-uk^2/(2b)}
           e^{\frac{1-w}{1+w}\frac{h}{8t}}v_{t(1+w)},\\
   u_{1,X}
       &=-\frac{\sqrt2}{\mathcal O(0)}e^{-bv-uk^2/(2b)}
                e^{h/(8t)}(g_t-d_Xv_t),\\
   d_X&=-\tfrac12-\mathcal O'(0)/\mathcal O(0).
 \end{aligned}                                                       \tag{3}
$$
第一式是半平面稿 (3) 后的横向 Gaussian 换元。第二式在 $w=0$ 微分，因在固定内圆上有严格的长度指数余量，可先在任意有界的外部紧带上微分，再用普通向量全纯性识别。$d_X$ 由同一条切线的二点决定。$\mathcal O'(0)/\mathcal O(0)$ 也可写成
$$
            \int_{-\pi}^{\pi}\cos\theta\,
                 \log K_X\!\left(\cos(\theta/2)\right)
                              \frac{d\theta}{2\pi}
$$
由外函数 Poisson 公式即可，端点的对数奇性可积。

若 $u_{1,X}=0$，对几乎处处 $b$ 有 $g_t=d_X v_t$，再由连续性对所有 $t$ 成立。按[一枚未来截锥的等号](logarithm.md#一枚未来截锥的等号)末段，磁质量为单幂且长度差型为零，因此固定。反向[内函数稿 (4)–(5)](inner.md#每个实边点上的同一平方)已给固定时 $S_X$ 为常向量。即得 (1)。

## 圆周上的非负密度

写 $U_X(\theta)$ 表圆周 $w=e^{i\theta}$ 的边值，$-\pi<\theta<\pi$，
$$
       y=\tan(\theta/2),\qquad
       U_X(\theta)=S_X(y),\qquad
       V_X(\theta)=U_X(\theta)-S_X(0).
$$
以下 $V_X$ 与热波的一次系数不同。各边界向量范数为一。在任一固定切线上，普通圆周 Fourier 理论适用，因为径向极限除一点外存在，且内圆模至多一。由[内函数稿 (5)–(6)](inner.md#每个实边点上的同一平方)，
$$
 \begin{aligned}
   K_X^\circ(\theta)
       &:=-i\langle U_X(\theta),\partial_\theta U_X(\theta)\rangle\\
       &=\frac{1+y^2}{2}k_X(1,y)
         =\int_{-\pi}^\pi
          \frac{\|V_X(\theta)-V_X(\phi)\|^2}{|e^{i\theta}-e^{i\phi}|^2}
                                 \frac{d\phi}{2\pi},\\
   \int K_X^\circ(\theta)\,dm_*
       &=\Pi(1/2+i y/2).
 \end{aligned}                                                       \tag{4}
$$
中间等式只须在半平面的差平方中取 $t=\tan(\phi/2)$。末式用不变性和导数的端点平衡，$\Pi$ 是[条带稿](strip.md#开条带)的无权平均。特别若 $k_0(X)=k_X(1,0)$，可取 $r_0<p<1$ 使
$$
      \int k_0^p\,dm_*<\infty,\qquad
      \int_{-\pi}^\pi\|V_X(\theta)\|^2\frac{d\theta}{2\pi}
                                   \le 4K_X^\circ(0)=2k_0(X).
                                                                    \tag{5}
$$
末步只用弦长至多二。$k_0$ 有界，故 $V$ 在整份圆周与 $m_*$ 上平方可积，Parseval 给 $\sum_{n\ge1}a_n<\infty$。

再给端点以外的一阶导数上盖。由[条带稿的共同图界](strip.md#整条实轴上的共同图界)，所有 $\partial_y^j S_X(y)$ 共同有界。在 $[y-2,y+2]$ 内，用半平面稿 (5) 在零点的值，$\|S_X(\cdot)-S_X(0)\|_{L^2}^2\le C(1+y^2) k_0(X)$。按该稿的消矩插值，
$$
    \|\partial_y S_X(y)\|^2\le C_p ((1+y^2)k_0(X))^p .
$$
从而 $0<\delta<1/2$ 时
$$
     \int\sup_{|\theta|\le\pi-\delta}
                      \|\partial_\theta V_X(\theta)\|^2\,dm_*
                          \le C_p\delta^{-4-2p}.
                                                                    \tag{6}
$$
没有在 $w=-1$ 假设向量边值。

## 单位圆频率的幂尾

在 $|\theta|>\pi-\delta$ 上，(5) 与 $\|V_X\|\le2$ 给圆弧平方积分至多
$$
          C\min(\delta,k_0(X))\le C\delta^{1-p} k_0(X)^p .
$$
对 $0<h<\delta/2$，将 $\theta$ 与 $\theta+h$ 比较，跨端点者也按周期取。离端点 $2\delta$ 以内用上式，其余用 (6)。因而
$$
    \int\!\!\int_{-\pi}^{\pi}
       \|V_X(\theta+h)-V_X(\theta)\|^2
                     \frac{d\theta}{2\pi}\,dm_*
                \le C_p\big(\delta^{1-p}+h^2\delta^{-4-2p}\big).
$$
取 $\delta=h^{1/4}$，给 $O(h^{(1-p)/4})$。按 Parseval，左边是 $\sum_{n\ge1}|e^{inh}-1|^2 a_n$。对 $0<h<N^{-1}$ 作平均，$n>N$ 上平均系数有固定正下界，得 (2) 首行，$\eta=(1-p)/4$ 即可。

## 对数下界不从更高频借项

02 [线性下界 (2)](../../20261211-ising-c4-02-entropy/glide/average.md#结果)给充分大 $y$ 上 $\Pi(1/2+i y/2)\ge c y$。于是由 (4)
$$
           \int\!\!\int_{|\theta|\le\pi-\delta}
                 K_X^\circ(\theta)\frac{d\theta}{2\pi}\,dm_*
                           \ge c_1\log(1/\delta)
$$
于 $\delta$ 充分小。令 $M$ 大，$\delta=M^{-1/7}$。在 (4) 右边的差平方中，去掉 $\phi,\theta$ 圆周距离小于 $M^{-1}$ 部分。因 $|\theta|\le\pi-\delta$，所去掉部分用 (6) 及弦长与小弧长可比，积分至多
$$
                 C M^{-1}\delta^{-4-2p}=o(1).
$$
其余部分可把 $\theta$ 放回整圆来取上盖。按 $\phi-\theta=\tau$ 作 Fourier 等距，对第 $n$ 项的系数为
$$
         \int_{1/M\le|\tau|\le\pi}
          \frac{|e^{in\tau}-1|^2}{|e^{i\tau}-1|^2}\frac{d\tau}{2\pi}
                                  \le C\min(n,M).
$$
第一种界将积分延至整圆，用有限几何和；第二种只用分子有界。因此 $\sum_{n\ge1}\min(n,M)a_n\ge c_2\log M$。对给定大 $N$ 取 $M=N^\eta$，严格高于 $N$ 的代价至多 $C$，由已证的幂尾。余下项的系数由 $n$ 上盖，故有 (2) 第二行。

## 相邻频率的抵消

在 (4) 先乘 $|1+e^{i\theta}|^2$ 再积分。由[条带稿的有号积分](strip.md#有号积分的适用范围)，
$$
   \int_{-\pi}^\pi |1+e^{i\theta}|^2
            \Pi(1/2+i y/2)\frac{d\theta}{2\pi}
        =\frac4\pi\int_\mathbb R
           \frac{\Pi(1/2+i y/2)}{(1+y^2)^2}\,dy<\infty .
$$
对 $(1+e^{i\theta})V_X(\theta)$ 用同一差平方。差落在 $V$ 上时由刚才的积分控制，落在前因子上时弦长直接抵消，余项由 (5) 控制。两项均已对 $m_*$ 积分。再次用整圆的 Fourier 等距即得 (2) 末行，因为 $n\ge2$ 的系数恰是 $u_{n,X}+u_{n-1,X}$。

**边界**　(2) 允许慢变的交替尾。该页没有证明实际磁点排除这样的尾，也没有把常项 $u_0$ 或单一中心频率的严格性误作总质量有限。
