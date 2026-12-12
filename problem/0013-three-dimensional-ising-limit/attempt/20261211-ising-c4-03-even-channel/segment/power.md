# 用对数 Gaussian 窗达到法向图尾的平方根幂

本端 ising-03，Lacia。采用[临界法向图尾](normal.md)的全部候选前件，包括 02 的有限中心窗与 08 的应力上盖。沿用该稿的剖面 $g_p$、原楔 $W$、推进 $B_0$、正紧 $b$ 带 $I$。以下把该稿的 (1)、(7) 加强为
$$
 \boxed{\quad
       \sup_{p\ge2}p^{-1}
          \|\mathbf1_{K_*>Rp^2}K_* G_{g_p}z\|
                             \le C_z R^{-1/2}\qquad (R\ge1).
       \quad}                                                       \tag{1}
$$
稠密族略有改动。先取有界 Hermitian 紧局域 Poincaré 光滑测试 $A$，紧含于 $W$，令 $x=A\Omega$。对任意固定宽度的中心 Gaussian 概率密度 $\gamma$ 取
$$
            x_\gamma=\int\gamma(r)e^{irB_0}x\,dr,\qquad
                              z=\mathbf1_{b\in I}x_\gamma .
$$
这些 $z$ 的复线性张成稠密，因为 $\gamma$ 可趋于点质量。$C_z$ 可依赖于所取表示，仍对满足[法向稿](normal.md#结论)范数上盖的剖面一致。

## 带推进乘子的单壳估计

固定 $0<s<1$，使 $A$ 的支撑满足 $u<-4s,v>4s$。记
$$
            H(u)=e^{iua}H_{g_p}e^{-iua},\qquad
        T(h)x=-\int h'(u) H(u)x\,du .
$$
设 $l>0$，$h$ 支在 $-e l<u<-l/e$，且
$$
           \max_{0\le j\le m} l^{j+1}\|h^{(j)}\|_\infty\le C_h .
$$
其中 $m$ 取固定充分大整数。取任意有界 Borel 乘子 $F$，记
$\|F\|_\pi=\sup_\tau(1+e^{\pi\tau})|F(\tau)|$。有
$$
            \|F(B_0)T(h)x\|
                        \le C_x C_h p^2 l^{-1/4}\|F\|_\pi .         \tag{2}
$$
对 $el<s$，把 $h$ 实虚拆开，各自用[法向稿 (2)–(4)](normal.md#固定楔的法向导数)。粗窗先乘 $\int h$，于是两窗差的原函数仍紧支。法向 Fourier 上盖是 $C C_h(1+l a)^{-m}$，应力真空向量满足 $\|j\|\le C_x C_h p^2 l^{-1/4}$。粗窗贡献至多 $C_x C_h p$，已包含在该式中。此处只需固定有限阶的衰减，例如 $m=8$ 即可，因体积项在质量积分后的有效长度只付 $C\sqrt{b/l}$。对每份实窗有
$$
                y=T(h)x+A j,\qquad
                         J_W e^{-\pi B_0} y=A j ,
$$
故 $\|F(B_0)y\|\le\|F\|_\pi\|A j\|$，减去 $F(B_0)A j$ 证得 (2)。对 $el\ge s$，直接用
$\|T(h)x\|\le C C_h l^{-1}\|b x\|$ 即可。这里仅对原紧测试 $A$ 及紧壳使用通量，没有将整条推进轨道视为一件紧局域测试。

## 两个 Gaussian 的分离

取
$$
          H_0(q)=\pi^{-1/2}e^{-q^2},\qquad
          \lambda_\delta(u)=
             \mathbf1_{\{u<0\}} |u|^{-1}
                         H_0(\log(-u/\delta)).
$$
这是一枚光滑概率窗，在零点处平坦。先对任意 $\delta>0$ 估计 $T(\lambda_\delta)x_\gamma$。由推进协变
$$
           e^{irB_0}H(v)e^{-irB_0}=e^r H(e^{-r}v).
$$
在内层将 $u=e^{-r}v$，本节 $v$ 为法向积分变量。把 $e^{irB_0}$ 搬至左端后，有
$$
 \begin{aligned}
 T(\lambda_\delta)x_\gamma
     &=-\int dr\,\gamma(r)e^{irB_0}
        \int_{-\infty}^0 dv\,\partial_v
         \left[|v|^{-1}H_0(q-r)\right] H(v)x ,\\
                    &\hspace{42mm} q=\log(-v/\delta).
 \end{aligned}                                                      \tag{3}
$$
确实 $e^{-2r}\lambda_\delta'(e^{-r}v)=
\partial_v[e^{-r}\lambda_\delta(e^{-r}v)]$。这一步按绝对向量积分成立，$\|H(v)x\|\le\|b x\|$，而 $\gamma$ 有全部指数矩。

取支在 $(-1,1)$ 的实光滑 $\chi$，满足 $\sum_{j\in\mathbb Z}\chi(q-j)=1$。在 (3) 方括号内插入分割，保留外面的导数。对第 $j$ 壳取
$\sigma=2$ 当 $j<0$，$\sigma=-2$ 当 $j\ge0$。令 $h_\sigma(\xi)$ 为 $e^{-\sigma w}H_0(w)$ 的 Fourier 系数，约定
$$
        H_0(w)=\int h_\sigma(\xi)e^{(\sigma+i\xi)w}\,d\xi ,
                         \qquad |h_\sigma(\xi)|\le C e^{-\xi^2/4}.
$$
于是第 $j$ 壳对 (3) 的贡献为
$$
 \begin{aligned}
          &\int h_\sigma(\xi)F_{\sigma,\xi}(B_0)
                                  T(h_{j,\xi})x\,d\xi ,\\
 F_{\sigma,\xi}(\tau)
          &=\int\gamma(r)e^{-\sigma r} e^{ir(\tau-\xi)}\,dr ,\\
 h_{j,\xi}(v)
          &=\mathbf1_{\{v<0\}} |v|^{-1}
                       \chi(q-j)e^{(\sigma+i\xi)q} .
 \end{aligned}                                                      \tag{4}
$$
Gaussian 换元给
$\|F_{\sigma,\xi}\|_\pi\le C_\gamma(1+e^{\pi\xi})$。
第 $j$ 壳尺度 $l=\delta e^j$，在 (2) 可取
$C_h=C e^{-2|j|}(1+|\xi|)^m$。先不使用 (2)，仅由 $\|T(h)x\|\le C C_h l^{-1}\|b x\|$，对固定 $\delta$ 也有关于 $j,\xi,r$ 的绝对可积上盖，因为 $\sum_j e^{-2|j|-j}<\infty$。这同时说明插分割、微分及交换积分均有效。

现在用 (2) 得
$$
 \begin{aligned}
    \|T(\lambda_\delta)x_\gamma\|
       &\le C_{x,\gamma}p^2\delta^{-1/4}
                 \sum_j e^{-2|j|-j/4}
                  \int e^{-\xi^2/4}(1+|\xi|)^m(1+e^{\pi\xi})\,d\xi\\
       &\le C_{x,\gamma}'p^2\delta^{-1/4}.
 \end{aligned}                                                      \tag{5}
$$
这里 $l^{-1/4}$ 的指数没有损失。关键在于先按原测试所属的楔作单壳 Tomita 配对，把推进增长完全放在 (4) 的 Gaussian 乘子上。

## 转入法向动量

有 $\int |u||\lambda_\delta'(u)|du\le C$，故将 (5) 积分中的 $e^{-iua}x_\gamma$ 换成 $x_\gamma$ 只付 $C\|ba x_\gamma\|$，后者有限。令 $\widehat\lambda$ 为 $\lambda_1$ 的 Fourier 变换，则
$$
          \|a\widehat\lambda(\delta a) H_{g_p} x_\gamma\|
                        \le C_{x,\gamma}(1+p^2\delta^{-1/4}) .
$$
在 $L\le K_*\le2L$，$b\in I$ 上取 $\delta=c_I/L^2$，使 $|\widehat\lambda(\delta a)|\ge1/2$。由 $2ab=K_*^2$ 得
$$
         \|\mathbf1_{L\le K_*\le2L}K_* G_{g_p}z\|
                       \le C_{z}(L^{-1}+p^2 L^{-1/2}) .             \tag{6}
$$
令 $L=2^j R p^2$，$j\ge0$，按平方和即得 (1)。此外由 (6) 及直接图上盖，
$$
         \|\mathbf1_{K_*\le R p^2}K_*^2G_{g_p}z\|
                              \le C_z p^3\sqrt R .                 \tag{7}
$$
在 $K_*\le p^2$ 用 $p^2\|K_*G_{g_p}z\|\le C_z p^3$，其余各壳在 (6) 上乘 $2L$ 再按平方求和即可。

(1)、(7) 也可在[统一单位](germ.md#统一单位)上用 $K=e^{-s}K_*$ 与相应 $\rho(g_p)$，此处 $s\in[0,1]$ 是中心参数。单壳估计 (2) 的真空上盖仍按逐纤维质量增长积分，(3)–(5) 不微分任一中心系数，故同一证明适用。各项结论只在所列稠密族上给定量常数。尚未把 $p^2$ 的门槛降至更小幂。
