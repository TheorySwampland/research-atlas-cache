# 用保持反向光轴的零旋转消去任意阶横向误差

ising-max-03，Lacia。2026-12-12 UTC。采用[横迹 (1)–(3)](trace.md)的真实谱交、逆权和候选输入。$a$ 外标架，$4ab=k^2+M^2,\ \eta=k/\sqrt a$。保持 $a$ 的零旋转导数取 $a\partial_k$，这时 $\partial_k$ 固定 $a$ 和整个内部变量。$T$ 表将 $\eta$ 的 Fourier 逆像对位置积分。

## 带纵向零点的版本

给定 $N\ge1$、$\lambda>0$。取偶整函数 $m$，在实轴有界，且 $m(z)/z^{2j}$ 对 $0\le j\le N$ 均为支在 $[-2\lambda,2\lambda]$ 的有限测度的 Fourier 变换。特别 $m$ 在零点有至少 $2N$ 阶零。对任意 $v\in\mathcal S_{L,r}$ 置 $w=m(\sqrt a)v$，则 $w\in\mathcal S_{L+\lambda,r}$。存在绝对常数 $C_*$ 使对 $R\ge r,\ D\ge1$，
$$
   \boxed{\quad
      \|p^a_{L+\lambda,r}w\|\le C_D(R/r)^\delta
         \left[
          \frac{\|(1+RM/\sqrt a)^{-D}Tw\|}{\sqrt r}
                   +\left(\frac{C_*r}{R}\right)^{N+1}\|w\|
         \right].
      \quad}                                                        \tag{1}
$$
常数不依赖 $L,r,N,m$ 或 Fourier 测度的总变差。若删去质量权，将右边对 $R$ 优化，即得
$$
      \|p^a_{L+\lambda,r}w\|\le C
        \left(\|Tw\|/\sqrt r\right)^{1-\delta/(N+1)}
                                \|w\|^{\delta/(N+1)} .               \tag{2}
$$
这次 $p^a$ 的纵预算已扩大。不能直接把左侧改为原来未乘 $m$ 的投影。

**证明。** 固定实偶 Schwartz 窗 $\chi$，$\chi(0)=1$，Fourier 支在 $[-1/2,1/2]$。置 $n=N+1$，
$$
   \chi_n(z)=\chi(z)\operatorname{sinc}(z/(2n))^n,\qquad
   w'=\chi_n(2R\sqrt b)
           \sum_{j=0}^N\frac{(-k)^j}{j!}\partial_k^j w ,
   \qquad\operatorname{sinc}(t)=\frac{\sin t}t .
$$
各项最终均是普通向量，由 $|k^j\partial_k^j w|=|\eta^j\partial_\eta^j w|$ 和下述横支撑上盖。主张
$$
        w'\in\mathcal S_{L+\lambda,r+R},\qquad
            \ell_l(w')=\ell_l(w)\quad(l=0,1,\ldots).                 \tag{3}
$$
不能事先假设 $\partial_k$ 保守两上端。为此先在 $v$ 上乘 $\phi(\epsilon\sqrt a)$，$\phi$ 为偶 Schwartz 窗、零点取一、Fourier 支在 $[-2,2]$。只多付纵向 $\epsilon$，有任意次 $a$ 图，并因 $Q_-$ 的横支撑有任意次 $a\partial_k=\sqrt a\,\partial_\eta$ 图。现在每一项按下列顺序实现。

* 先对磨光后的 $v$ 用 $(a\partial_k)^j$。零旋转保持 $Q_-$，对 $Q_+$ 的上端由 12 上谱三角只增加 $O(|t|)r$ 的平方根宽。取固定次差商再用闭性即保原上端。
* 乘 $m(\sqrt a)/a^j$，只付纵向 $\lambda$。再乘 $\chi_n(2R\sqrt b)$，只付反向 $R$。两者都由余弦传播，因为 $\chi_n$ 的 Fourier 支在 $[-1,1]$。
* 最后乘 $(-k)^j/j!$。此时任意次 $a,b$ 图均在，由 $|k|\le2\sqrt{ab}$ 有任意次能动量图。每次物理动量微分用余弦差商，不增加两轴上端。

最末的 $k^j$ 在 $j>0$ 时消去整条 $a$ 轴的系数，零次项的额外 $b$ 窗在此轴取一。所用的每个余弦在零质量锥的乘法只读有限次 Taylor 项，沿用存留稿的证明。撤掉 $\phi$ 时，全部输出只需去掉同一乘子 $\phi(\epsilon\sqrt a)$，因为它与 $\partial_k$ 在此标架对易。由普通收敛、两份谱的右连续性和各固定系数在稍大共同带上的连续性得 (3)。

按 $\mathcal K_a$ 值 Taylor 余项，因 $w^\vee$ 也支在 $[-r,r]$，
$$
   \left\|\sum_{j=0}^N\frac{(-\eta)^j}{j!}\partial_\eta^j w(\eta)
                    -(2\pi)^{-1/2}Tw\right\|
             \le\sqrt{r/\pi}\,\frac{(r|\eta|)^n}{n!}\|w\| .
$$
由 $2\sqrt b\ge|\eta|$，$|\operatorname{sinc}(R\sqrt b/n)|\le\min(1,2n/(R|\eta|))$。故乘 $\chi_n$ 再在 $\eta$ 上取二次范数，误差至多
$C\sqrt{r/R}(2e r/R)^n\|w\|$。常数项同横迹稿 (2)。代 (3) 和横迹稿 (1) 得 (1)，可取 $C_*=2e$。(2) 取 $R/r=C_*\max(1,(\sqrt r\|w\|/\|Tw\|)^{1/n})$，零迹时用极限。

## 高纵频的选择

具体可取 $u=\operatorname{sinc}^2(\lambda z/(2N))$，
$$
      m_N(z)=\sum_{j=N}^{2N}\binom{2N}{j}(1-u)^j u^{2N-j}.
$$
在实频 $0\le m_N\le1$，且
$$
      |z|\ge 8N/\lambda
        \quad\Longrightarrow\quad 1-m_N(z)\le4^{-N} .               \tag{4}
$$
因为 $u\le1/16$，余和有至少 $N$ 个 $u$ 因子。另一方面 $1-u$ 至少二阶零。每个因子的 Fourier 半径相加至多 $2\lambda$。除以 $z^{2j}$ 后仍有相同半径的有限测度表示，确实逐次除以 $z$ 是对零总质量测度取支撑不扩张的紧支原函数再乘常数。故 (1) 可以同时做到截去纵向低频、固定纵宽和固定大倍 $R/r$ 下误差以 $N$ 指数下降。门槛 $8N/\lambda$ 施于 $\sqrt a$。没有把解析乘子换成真实锐截断。

