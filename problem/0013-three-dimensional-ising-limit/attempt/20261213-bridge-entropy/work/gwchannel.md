# 无实时间尾的判别与带可变振幅的反平方势投影

## 1　只有光锥端点时的精确形状

采用[水平因果域](eheight.md)、[前沿跳跃第 2 节](fwedge.md)、[远壁分离系数 (6)](flsign.md)、[位移质量谱 (2)–(5)](gwsum.md)和各自候选上游。以下为纸面候选。仍是一张正硬壁，$P_t(\tau)=H_t((\tau,0))$，$b(t)=-m'(t)$。在每个固定高度 $t>0$，下列两条等价。

* 实时间跃变 $\lim_{\epsilon\downarrow0}[P_t(\epsilon+iT)-P_t(-\epsilon+iT)]$ 在开集 $|T|>t$ 是零分布。
* 有
$$
     H_t(x)=\frac{a(t)}{(|x|^2+t^2)^3},
                         \qquad a(t)=\frac{2}{\pi}t^4 b(t).        \tag{1}
$$

第一条说跃变只能支在两个光锥端点。它比首奇点在端点强，这里未假设任意实际切线都具有第一条。由[形状平方 (1)、(5)](flshape.md)，这也正是该高度 $E_t=0$ 的判别。

证明。若只有端点，由[跳跃稿第 2 节](fwedge.md)，$P_t$ 延拓到全平面去掉 $\pm i t$。在半径 $\delta\ll t$ 的穿孔邻域上有
$$
             |P_t(\tau)|\le C_t\,\delta^{-3-\beta},
                   \qquad \delta=|\tau\mp it|,\qquad \beta<1 .
$$
确实实部离零至少 $\delta/8$ 时用 $C |\Re\tau|^{-3} g(|\Re\tau|)$；其余情形取以 $\tau$ 为心、半径 $\delta/2$ 的圆盘作对数平均。故至多三阶极点。无穷处以同样方法、半径取 $|\tau|/4$，得趋零。于是 $(\tau^2+t^2)^3P_t(\tau)$ 是多项式。由实轴上六次尾它只能是常数，整面积分给 (1) 系数。反向由显式有理式。

## 2　由两个远端方向确定同壁核

下面假定在**所有**正高度满足 (1)，不要求伸缩固定。由[远端比 (6)](flsign.md)
$$
       H_t(r)=q_*(t) K_X(r)[1+O((t/r)^\eta)]
                          \qquad (r\ge16t)
$$
可知
$$
              K_X(r)=C_D r^{-6},\qquad q_*(t)=a(t)/C_D             \tag{2}
$$
有同一个正 $C_D$。确实固定 $t$ 送 $r\to\infty$，$r^6K_X(r)$ 的极限存在且必须同时等于每个 $a(t)/q_*(t)$。再固定 $r$ 送 $t\to0$ 就得 (2)。磁化振幅 $b(t)$ 尚未定。

## 3　水平位移投影的精确解

用[质量谱稿 (2)](gwsum.md)的规范，$\rho_D$ 为位移自身，$\nu_t$ 为磁点与位移的交叉。由 (1)、(2)，
$$
      d\rho_D(\mu)=\frac{\pi C_D}{32}\mu^5\,d\mu,\qquad
      d\nu_t(\mu)=\frac{\pi a(t)}{4t^2}\mu^3 J_2(\mu t)\,d\mu .     \tag{3}
$$
$J_2$ 是二阶 Bessel 函数。第一式由 $\int_0^\infty s^5K_0(s)ds=64$，第二式由
$$
       \int_0^\infty \mu^3 J_2(\mu t)K_0(\mu r)d\mu
                         =\frac{8t^2}{(t^2+r^2)^3}.
$$
将 $K_0$ 写成[质量谱稿第 3 节](gwsum.md)的积分，再用
$\int_0^\infty \mu^3 e^{-c\mu^2}J_2(\mu t)d\mu=t^2(2c)^{-3}e^{-t^2/(4c)}$ 即得。后一式由幂级数求和。谱唯一性也可直接先在 $r>0$ 对另一水平轴作 Fourier 变换，得正时间 Laplace 谱，固定非零横向动量即可反演。

记 $k\ge0$ 为水平动量模，$\widehat C_+(k)$ 是正壁磁协方差在水平面 Fourier 后的高度核。令
$$
      \mathcal L_k=-\partial_t^2+k^2+\frac{15}{4t^2},\qquad
      \chi(t)=\sqrt{\frac{8}{\pi C_D}}\,t^{3/2} b(t).
$$
导数算子取开半轴紧支测试的正二次型闭包，$M_\chi$ 表乘法。则有
$$
 \boxed{\qquad
         M_\chi\mathcal L_k^{-1}M_\chi
              \ \preceq\ \widehat C_+(k)
              \ \preceq\ \Phi\big(\sqrt{k^2-\partial_{t,D}^2}\big).
          \qquad}                                                  \tag{4}
$$
第二个导数取半轴 Dirichlet 边值。零动量可按正动量递降至零的二次型极限，先在光滑紧支于开半轴的测试上理解。

右边由[镜像差 (1)](ehyperbolic.md)在该动量使用同一平面波大窗，真空差及正壁核的水平尾可积。左边由质量正矩阵在位移槽取正交投影。具体对高度窗 $f$，投影给出的正质量测度为
$$
      \left|\int f(t)\frac{d\nu_t}{d\rho_D}(\mu)\,dt\right|^2
                    d\rho_D(\mu).
$$
从 $\rho_{ff}$ 扣去它保持非负，由每个质量的 Schur 补，亦可先对质量分段常数测试作谱 Cauchy 后取极限。投影后作水平 Fourier，即乘 $(\mu^2+k^2)^{-1}$ 积分，得到核
$$
     \chi(t)\chi(u)
         \int_0^\infty
              \frac{\sqrt{\mu t}J_2(\mu t)\sqrt{\mu u}J_2(\mu u)}
                              {\mu^2+k^2}\,d\mu .                  \tag{5}
$$
这也是只取位移谱贡献所得的精确核。变换核 $\sqrt{\mu t}J_2(\mu t)$ 来自六维径向 Fourier 变换，将径向函数乘 $t^{5/2}$ 后就是半轴酉变换。对角化径向负 Laplace 得 $\mu^2$，共轭离心项为 $5\cdot3/(4t^2)$，故 (5) 是 (4) 左端。紧支远离原点的光滑径向函数在六维一阶 Sobolev 空间的径向部分稠密，普通截断即可，因而此处确为所取的正二次型闭包。

## 4　可变磁幅的局部代价

由 (4) 的对偶形式，任意开半轴光滑紧支 $f$ 有
$$
    \int_0^\infty \frac{|\mathcal S(\chi f)(p)|^2}
                              {\Phi(\sqrt{k^2+p^2})}\,dp
       \le\int_0^\infty
            \left[|f'|^2+(k^2+15/(4t^2))|f|^2\right]dt .          \tag{6}
$$
确实对任一高度测试 $h$，将 $\langle h,\chi f\rangle$ 写成 $\mathcal L_k^{-1/2}(\chi h)$ 和 $\mathcal L_k^{1/2} f$ 的配对，再用 (4) 与 Hilbert 对偶。若仅在紧支 $h$ 上作，此时用连续延拓得到[Hardy 稿第 4 节](gwhardy.md)的变换代表，代表即 $\mathcal S(\chi f)/\sqrt{\Phi(\sqrt{k^2+p^2})}$，可对奇 Schwartz 测试反演识别。$k=0$ 也可用单调收敛。

取 $k=0,\ f(t)=\sqrt t\,\xi(T)$，其中 $T=\log t$、$\xi$ 光滑紧支。记 $\gamma_X(T)=tb(t)/g(t)$，在 (1) 下 $M(t)=t^2b(t)$，故正是[跨尺度稿](gwsum.md)的 $\gamma_X$。由[Hardy (1)](gwhardy.md)，有
$$
 \boxed{\begin{split}
    \int W_X(T)|\gamma_X(T)\xi(T)|^2dT
       &+\tfrac12\iint\mathscr J_X(T,U)
             |\gamma_X(T)\xi(T)-\gamma_X(U)\xi(U)|^2 dT\,dU\\
       &\le\frac{\pi C_D}{8}
                            \int (|\xi'|^2+4|\xi|^2)\,dT .
 \end{split}}                                                       \tag{7}
$$
因为 $\chi f=\sqrt{8/(\pi C_D)}\,t g(t)\gamma_X(T)\xi(T)$，而 $\int|f'|^2dt=\int(|\xi'|^2+|\xi|^2/4)dT$。相比一般有尾的[区间不等式 (1)](gwsum.md)，此处允许任意有号包络，二次型全保留且没有未定端点常数。还可在 (6) 中用任意非零水平波数。

(7) 并未强迫 $\gamma_X$ 恒定，因右侧除去第一项后的差额未必耗尽。即便它恒定，也要再比较 $g(t)$ 在不同倍率的变化。这个投影分离了首奇点位置以外的振幅，但没有证明 C。
