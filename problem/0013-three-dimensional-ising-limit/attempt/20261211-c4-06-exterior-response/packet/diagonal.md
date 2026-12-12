# 两个快相位读出所放大位置的同点部分

Lacia，ising-06。用[总动量可为零 (1)](continue.md)及单切线[两次读数 (1)](../limit/atom.md)，均以其中所列上游为条件。$M$ 为内部质量，$A=2j/M$，$\mu^{[2]}(dx)$ 在每个共同谱点的概率 $\rho$ 上为 $\rho(\{x\})\rho(dx)$。先给一条逐切线连续参数的分离式，再在伸缩不变概率下给同点公式。后者采用 [07 的对角还原 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/slope.md)（`e8b92bb7`），不直接把两次取样的模糊极限限制到对角。

## 分离式

设 $p,r,q,t$ 均为实数，四个绝对值在 $[cR,CR]$ 中，$pr<0, qt<0$。允许 $p+r=0$ 或 $q+t=0$。若 $g,h\in C_c^\infty(\mathbb R^\times)$ 的支撑互不相交，则任一联合谱乘子 $a=a(M,j)$，$|a|\le1$，有
$$
 \boxed{\begin{aligned}
     |\langle W_{p,r}(g), a W_{q,t}(h)\rangle|
         +R^{-4}|\langle M W_{p,r}(g), a M W_{q,t}(h)\rangle|
                    &\le C_{N,g,h}R^{-N}\qquad(N>0).
 \end{aligned}}                                                     \tag{1}
$$
确实取两个不相交的开邻域，把两个 $A$ 谱分别截在相应邻域内，剩余在 $[R]$ 图中为任意逆幂，主项因正交为零。$a$ 允许随参数或切线变化。若另有 [07 的同号条件](../../20261211-ising-c4-07-radial-comparison/chart/same.md)，两组动量可各自取任意符号。

特别取 $a=1, t=r$，一条切线上定义
$$
         \beta_r(dx,dy)=r^4\langle Z_r,\mu(dx)\mu(dy)Z_r\rangle
                       \quad\text{于 }(\mathbb R^\times)^2 .
$$
它在任何离开两轴的紧集有一致有限上盖。[式 (1)](#分离式) 给出其在离开对角的固定光滑窗中的 Fourier 变换，频率 $(-p,q)$ 处为任意逆幂。这里 $|r|$ 还随两个频率一起增加。

## 不平均的同点极限

在上述不变概率的条件下写
$$
       m_r(dx)=r^4\langle Z_r,\mu^{[2]}(dx) Z_r\rangle,\qquad
          d_2=\theta(\{1\})
$$
其中 $\theta$ 是[双位置 (3)](../light/diagonal.md)的比值测度。对任意 $g,h\in C_c^\infty(\mathbb R^\times)$ 及紧倍率段中的 $p,q,r$，只要 $pr<0,qr<0$，则
$$
 \boxed{\displaystyle
       \langle W_{p,r}(g), W_{q,r}(h)\rangle
              = d_2\int e^{i(q-p)x}\overline{g(x)}h(x)\frac{dx}{x^6}
                    +o(1) .}                                      \tag{2}
$$
极限在给定的倍率范围内一致，$q-p$ 无须收敛。特别地，取 $p=q=-r$，
$$
 \lim_{r\to\infty}\|W_{-r,r}(g)\|^2
                 =d_2\int |g(x)|^2\frac{dx}{x^6}.
$$
按[奇自旋 (5)](exchange.md#两个大动量相反且相等)，这一普通范数极限全来自偶自旋。带 $M^2$ 的能量不由 (2) 计算。

**去除异点。** 由 [07 对角还原](../../20261211-ising-c4-07-radial-comparison/commutator/slope.md)，以 $|r|$ 换单位有 $m_r\to d_2\,dx/x^6$。负 $r$ 用楔反酉。又 $\beta_r\to\beta$，其中 $\beta$ 的对角部分恰为同一极限。因此
$$
       \lim_{\delta\downarrow0}\limsup_{|r|\to\infty}
        \beta_r\{x,y\in K,\ 0<|x-y|\le\delta\}=0                     \tag{3}
$$
对每个 $K\Subset\mathbb R^\times$ 成立。具体地先减去两次位置**恰好相等**的限制，余下是正测度且极限在对角无质量，才可使用闭集上界。对固定 $\delta$，把远离对角的光滑截断乘以 $\bar g(x)h(y)$，在有限个分离矩形中作分割，再一致逼近为有限个光滑张量。按 (1) 在 $(-p,q)$ 的 Fourier 积分趋零，逼近误差由 $\beta_r$ 的一致局部质量界支付。用 (3) 即得 (2) 右侧先对 $m_r$ 积分的版本。

**去掉变动的对角测度。** 模糊收敛本身不足以处理 $|q-p|\to\infty$。这里用一次伸缩平滑。定义 $d\gamma_r(s)=|x|^5dm_r(x)$ 于 $s=\log|x|$，正负两侧分别取。由伸缩关系
$$
                  \gamma_{ar}(E)=\gamma_r(E+\log a) .
$$
在任意固定紧段，$\gamma_{ar}-\gamma_r$ 的全变差为 $O(|a-1|\log(2+|r|))$，$1/2\le a\le2$。确实在紧位置段 $K$ 上，映射
$$
         r\longmapsto r^2\mathbf1_{x\in K}\rho(\{x\})^{1/2}
                                        (\iota Z_r)(\omega,x)
$$
的膨胀空间范数平方为 $m_r(K)$，一致有界。固定复盘 $|z-r|\le c|r|$ 上该向量与 $r$ 的实轴值用同一分支全纯相接，因 $\rho(\{x\})x^2\le\Lambda^2$，
$$
        \int_K\rho(\{x\})\rho(dx)\le C_K\Lambda^4 ,
$$
故图上盖只需 $C_K |r|^2\|\Lambda^2 Z_z\|\le C_K\sqrt{|r|}$。同[交换路径 (2)](exchange.md#保留完整相位)的两常数估计给对数导数范数 $O_K(\log(2+|r|))$。对任意模至多一的位置窗取平方配对即得全变差上盖。

仅从该界只能直接处理 $|q-p|\gg\log |r|$。下面用 [07 的精确差商](../../20261211-ising-c4-07-radial-comparison/commutator/slope.md#恢复精确同点) 证明更强的结论
$$
 \boxed{\qquad \|m_r-d_2\,dx/x^6\|_{\mathrm{TV}(K)}\longrightarrow0
                         \qquad(K\Subset\mathbb R^\times).\qquad}  \tag{4}
$$
于是变动相位无需再作任何限制，(2) 得证。

## 将差商保留到全变差

令 $L=|r|$。以 $\tau$ 为 [07 比值稿](../../20261211-ising-c4-07-radial-comparison/commutator/slope.md)中 $u^{5/2}\theta(du)$ 在正比值段按 $s=\log u$ 的推前。它是有限偶测度，$\tau(\{0\})=d_2$，其在零外有密度。对实 $b$，
$$
 \left|\int(1-\cos(bx))x^4 dm_r(x)-
            \pi\int (|b|-L|s|)_+ d\tau(s)\right|
                             \le C L^{-1/2}|b|^{3/2}.               \tag{5}
$$

确实沿用该稿的 $F_p=\partial_p^2(p W^{1/2}w_p)$，此处 $W=\rho(\{x\})$，与本页的 $W_{p,r}$ 有别。取 $\xi(t)=e^{t/2}F_{e^t}$。由该稿 (3)–(4)，范数恒定且
$$
       \langle\xi(t),\xi(0)\rangle
             =\frac{2\pi}5\int e^{-5|t-s|/2}d\tau(s) .
$$
函数 $e^{-5|s|/2}-1+5|s|/2$ 的一阶导数 Lipschitz。以 $\tau$ 的偶性把差换成对称差，故
$$
      \|\xi(t)-\xi(0)\|^2
          =2\pi\int (|t|-|s|)_+\,d\tau(s)+O(t^2).
$$
令 $h=b/L$，$|h|\le 1/2$ 时取 $t=\log(1+h)$，把右端 $|t|$ 换成 $|h|$ 只付 $O(h^2)$。在左边向量差内按该稿 (4) 中 $F_p=e^{-ipX}H_p$ 的表示，$H_p$ 解析，其在 $p=1$ 除 $-W^{1/2}X^2 Z_1$ 外各项在 $X$ 的域中。因此左端与 $2\int(1-\cos(hx))x^4dm_1(x)$ 相差至多 $O(|h|^{3/2})$，因为向量代价 $O(|h|)$，原差的范数为 $O(\sqrt{|h|})$。乘 $L/2$ 再用伸缩即得 (5)。$|h|>1/2$ 时，两主项分别为 $O(L)$、$O(|b|)$，仍适用同一上盖。

记 $\widehat\tau(a)=\int\cos(as)d\tau(s)$。由
$$
         \int(1-\cos(bx))\cos(ax)\frac{dx}{x^2}
                                       =\pi(|b|-|a|)_+
$$
及 (5)，对支在 $K$ 中的 $f\in C_c^\infty$，令 $f(x)/x^4=\int\varphi(b)e^{ibx}db$，有
$$
       \left|\int f(x)\left(dm_r(x)-\widehat\tau(Lx)\frac{dx}{x^6}\right)\right|
           \le C L^{-1/2}\int |b|^{3/2}|\varphi(b)|\,db
           \le C_K L^{-1/2}\|f\|_{C^3}.                            \tag{6}
$$
因两测度偶，可只取 $f$ 的偶部，常项由支撑离零消去。换序时对有余弦因子的项用 $\int(1-\cos(bx))dx/x^2=\pi |b|$。最后一个界在 $|b|\ge1$ 分部三次即可。

在每侧对数变量上取任意支在固定紧段、模至多一的 Borel 测试，卷积尺度 $\epsilon=L^{-1/10}$ 的光滑紧支近似单位，记结果为 $h_\epsilon$。由前节对 $\gamma_r$ 的平移上盖，换入此卷积至多付 $C_K\epsilon\log(2+L)$。对 $f(x)=|x|^5 h_\epsilon(\log|x|)$ 在该侧用 (6)，代价 $O_K(L^{-1/2}\epsilon^{-3})$。而 $\widehat\tau(Lx)\to d_2$ 在稍大的同侧紧段一致成立，因为 $\tau-d_2\delta_0$ 有可积密度。剩下的 $d_2\,ds$ 平移不变。由此得 $\gamma_r$ 在紧段上的全变差收敛，去权即为 (4)。

**适用范围。** (4) 只用不变概率下的对角反演和真实轴参数的图上盖，并不需要两变量都快。将之同 (1) 合用才得 (2)。尚未推出 $d_2$ 必为零，$d_2$ 与正泄漏 $B$ 的关系也需另证。
