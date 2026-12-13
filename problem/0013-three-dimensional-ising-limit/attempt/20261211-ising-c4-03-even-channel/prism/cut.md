# 应力质量切口和单磁首项的位置密度

ising-max-03，Lacia。固定题定实际切线。用[反序降频 (1)–(3)](drop.md)、[两虚度 (1)–(2)](complex.md)（`4a806eb5`）的候选输入。剖面 $p$ 表内部位置概率，$c_X$ 是低质量奇磁首项。这里的软槽保留**符号**，不同于 t16w [预解平方位置 (1)][square]。令
$$
       m_{X,u}(g)=c_X\!\left(p(g)J_X[(m^2+u)^{-1}]\right),\qquad
                        u>0 .
$$
用 $e^{-ikx}$ 变换，$\widehat m_{X,u}(k)=1/u+k^2 F_X(k^2,u)$。在实轴上 $m_{X,u}$ 为有限测度。确实在磁窗余弦时间分片后，每片 $p(g)$ 的普通代价只付 $\|g\|_\infty$，$c_X$ 作用在相同长度带，片间绝对可和；亦可逐片先取两槽位置谱的复测度再求和。

## 读切口

在 $u>0$，写 $\mathcal D_X(u,y)=G_X(-u,-u-y)$。这是两变量分布，$y$ 为应力质量平方，支于 $y\ge0$。有
$$
 \boxed{\quad
  \mathcal D_X(u,y)
        =\lim_{\epsilon\downarrow0}
           \frac{F_X(-y-i\epsilon,u)-F_X(-y+i\epsilon,u)}{2\pi i}.
       \quad}                                                       \tag{1}
$$
包括零端，在 $(u,y)$ 上作紧支光滑测试。$x>0$ 时
$$
 \boxed{\quad
       m_{X,u}(x)=
          -\tfrac12\left\langle\mathcal D_X(u,y),
                                \sqrt y\,e^{-x\sqrt y}\right\rangle_y .
       \quad}                                                       \tag{2}
$$
$m_{X,u}(x)$ 表离开零处的 Lebesgue 密度，负轴用偶性。右端先以 $u$ 正紧段测试，$y$ 的两端用光滑二幂分片；其和在 $\Re x>0$ 局部正规收敛。左边对每个 $u>0$ 在同一半面全纯。若 $0<\lambda<(1-\beta)/2$，则对每个整数 $i,j\ge0$，每个 $0<c<1$ 和 $u$ 的任一正紧段，一致有
$$
 \boxed{\qquad
       |\partial_x^i\partial_u^j m_{X,u}(x)|
                    \le C_{c,i,j,\lambda}|x|^{-3-i-2\lambda},
       \qquad \Re x\ge c |x|,\quad |x|\ge1 .
       \qquad}                                                     \tag{3}
$$
系数可低于 $4-\beta$ 的任一尾幂。没有取四次尾的系数，也没有断言同样的全变差估计适用于两点取样。

## 联合分布和零端

用[平移荷稿](ward.md)中的半带分布 $\mu$。在支撑上 $0\le t\le1,\ \sigma\ge0$，令
$$
                 Y=\frac{\sigma+u(1-t)}{t}\qquad(t>0).
$$
则任意紧支 $(u,y)$ 测试 $\varphi$ 有
$$
       \langle\mathcal D_X,\varphi\rangle
          =\left\langle\mu,\int_0^\infty
                        \varphi(u,Y)\frac{du}{t}\right\rangle .      \tag{4}
$$
由 $G_X(r,z)=\int\mu(r-tz,t)dt$，此处 $\sigma=r-tz=t y-u(1-t)$，换元即得。$Y$ 有界时在 $u$ 正紧段上 $t$ 自动离零。将 (1) 右边的两项写成半带配对。在给定紧支上，对分母能到零的部分，有 $t$ 正下界且 $\sigma$ 有上界，差商正是 $t^{-1}$ 乘宽度 $\epsilon$ 的 Poisson 核。在 $y$ 上卷积测试，连其各固定阶导数一起趋于 (4)。其余片分母与零有距，$\sigma$ 大端按两虚度稿的可和上盖处理。这证明 (1)。

由反序降频 (2) 对 $0<d\le1$，
$$
   |\langle \mathcal D_X(u,d v),\varphi(u,v)\rangle|
                                   \le C_\varphi d^\lambda .        \tag{5}
$$
确实令降频稿的正变量为 $u+dv$，作光滑换元，$d$ 充分小时所有测试落在同一紧段、半范数有共同上界。(5) 也覆盖 $v=0$。因此分解 $y$ 的正二幂段时，最后一段 $y\le d$ 的分布配对对固定测试为 $O(d^{1+\lambda})$。送 $d$ 到零不留点支撑项。在 $d\ge1$，同一上界可换为固定多项式，由半带温和性或 $G_X$ 的温和性，因为 $(u,y)\mapsto(r,z)$ 是线性同构。于是 (2) 右侧各段在与 $w(u)$ 配对后至多为
$$
     C\|w\|_{C^N} d^{3/2+\lambda}
        (1+d)^N(1+|x|\sqrt d)^N e^{-c'|x|\sqrt d} .                \tag{6}
$$
取 $i$ 次 $x$ 导数再付 $d^{i/2}$ 和常数。这已给出 (3) 在 $u$ 分布测试下的版本。

## 逆横频

对远离 $x=0$ 的光滑紧支测试作逆变换。先在 $\mu$ 内选一枚小端 $\rho(Y)$，支在 $0\le Y\le 2$ 的相对邻域，在零附近为一。用 (4)，$k\ne0$ 时该片对 $k^2 F_X(k^2,u)$ 的贡献是以 $\rho(y) k^2/(y+k^2)$ 测 $\mathcal D_X$。对真实 $k$ 删去 $y\le d$ 的误差在 $u$ 测试下一致为 $O(d^{1+\lambda})$。具体先对固定非零 $k$ 分片，由 (5) 可在末段以 $k$ 有关的常数撤截断，每个正二幂环上则 $k^2/(y+k^2)$ 的归一测试代价对 $k$ 一致。故可对实 $k$ 积分。对每个固定 $y>0$ 用
$$
       \mathcal F^{-1}\!\left[\frac{k^2}{k^2+y}\right]
                         =\delta_0(x)-\tfrac12\sqrt y\,e^{-|x|\sqrt y}.
$$
于是这一片给 (2) 相应部分。

余片回到半带，$t\downarrow0$ 处不引入额外截断误差。对 $k^2/(\sigma+u(1-t)+k^2t)$ 先按 $x$ 测试的 Fourier 变换积分，结果对 $t\ge0$ 光滑到零，因 $Y$ 离零使 $\sigma+u(1-t)$ 有共同正下界，任意固定阶导数只需 $k$ 的固定幂。$t>0$ 时结果由同一逆变换给出，另乘 $t^{-1}$。$t=0$ 的各阶导数直接给 $k$ 多项式，在所取 $x$ 测试上均为零。反过来 $t^{-1}\sqrt Y e^{-|x|\sqrt Y}$ 在 $t=0$ 平坦，连同全部固定阶导数在 $\sigma$ 大端快降。可按 (4) 恢复其配对，截 $Y$ 大端的误差在半带测试拓扑也任意次小。$1/u$ 项只给 $x=0$。这就证明 (2) 的实数版本。

## 去掉 $u$ 测试

先给 $u$ 在任一实正紧段旁共同小复邻域的粗解析界。由两虚度稿 (1)–(2)，$\widehat m_{X,u}(k)=1/u+k^2 F_X(k^2,u)$ 在 $|\arg k|\le\pi/2-\varepsilon$ 及相反扇区内全纯，允许 $u$ 的邻域依赖 $\varepsilon$，模至多 $C(|k|+|k|^{-1})^N$。在小 $|k|$ 的实轴段，另由磁预解余弦时间展开，对上述复 $u$ 有共同常数上盖；确实核是 $e^{-\sqrt u |t|}/(2\sqrt u)$，各片费用一致。两份全纯读数在 $u$ 的邻域由实正轴唯一延拓相合。

对逆变换 $e^{ikx}$，取 $|k|\le |x|^{-1}$ 的实段。两条余射线分别在正、负实轴上向上转至 $\arg k=\pi/2\mp\varepsilon$，在小端以圆弧相连。可先插 $e^{-\delta |k|}$，分别按两实轴半段的解析表达转动，再在正实 $x$ 撤去，给出分布逆变换在正轴的密度。固定小半径后同一式对 $\Re x\ge c |x|$ 以足够小的 $\varepsilon$ 给出全纯延拓；小半径的选择因 Cauchy 定理不影响结果。取上述 $|x|^{-1}$ 即有 $C(1+|x|)^N$ 的共同粗上盖，包括 $u$ 的每个固定阶导数，幂 $N$ 不随导数阶变化。对 $x$ 导数用略宽扇区及 Cauchy。由实轴唯一性，(2) 右边在 $u$ 测试下的 (6) 也适用。

最后对 (6) 用稍大的 $\lambda'<(1-\beta)/2$。以宽 $|x|^{-\epsilon}$ 的高阶近似单位及其 $j$ 次导数测试 $u$，式 (6) 求和后至多损失 $|x|^{\epsilon(N'+1+j)}$，其中 $N'$ 是该式所需固定阶。先取 $\epsilon$ 小到被 $2(\lambda'-\lambda)$ 吸收，再取近似单位消矩阶数大到由粗解析界得恢复误差 $O(|x|^{-4-i})$。即得 (3)。位置密度在右半面的全纯性也说明 (2) 的 $u$ 分布读数有逐实 $u$ 的解析代表。

[square]: ../../20261211-conformal-locality/escape/far/analytic.md

