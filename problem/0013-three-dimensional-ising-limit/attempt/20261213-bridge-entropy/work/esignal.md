# 正壁膜的两支谱必须轮流占优，横向高频至少按膜宽衰减

## 1　质量谱与传递

采用[因果禁区 (1)](ecausal.md)、[同壁损失 (2)](elayer.md)、[膜内平移](emove.md)及所引候选输入。以下为纸面候选。记 $C=K_s,J_s$ 分别为双壁中同壁和对壁的位移协方差。坐标 $(t,x)$ 在壁上，取 Fourier 约定
$$
 C_k(t)=\int e^{-ikx}C(t,x)\,dx,\qquad
          \widehat J_s(k)=\int (J_s)_k(t)\,dt.
$$
后一式是**二维** Fourier 变换，模为 $|k|$，采用真空欧氏旋转及[低处恢复](dfield.md)给出的壁内转动不变性。对 $K_s$ 只用 $t>0$。

存在两份正的局部有限测度 $\rho_\pm$，为膜中面反射偶、奇位移组合的谱。令 $E_k(m)=(k^2+m^2)^{1/2}$。对一切 $k$ 和 $t>0$，
$$
 \boxed{\begin{aligned}
         (K_s\pm J_s)_k(t)
              &=\int e^{-t E_k(m)}\frac{d\rho_\pm(m)}{E_k(m)},\\
         \rho_\pm([0,M])&\le C M^6,\qquad
               \operatorname{supp}\rho_\pm\subset[c/s,\infty).
 \end{aligned}}                                                     \tag{1}
$$
记 $\mu_{\pm,k}$ 为 $d\rho_\pm/E_k$ 经 $E_k$ 推出的能量谱，$\mu_k=(\mu_{+,k}+\mu_{-,k})/2$，$\nu_k=(\mu_{+,k}-\mu_{-,k})/2$。$s$ 在这些记号中略去。由相隔 $s$ 的两壁在实时间上对易的后果，对每个实偶 Schwartz 函数 $q$，其 Fourier 支撑紧含于 $(-s,s)$ 时有
$$
 \boxed{\begin{aligned}
    \int E q(E)\,d\nu_k(E)&=0,\\
    2\int q(E)\,d\nu_k(E)/E&=q(0)\widehat J_s(k).
 \end{aligned}}                                                     \tag{2}
$$
即使谱在高处非常大，两个反射扇区在这一整类测试上的第一份权重完全相同，第二份权重之差只读原点。特别
$$
      0\le \widehat J_s(k)\le
                 C s^{-4}(1+s|k|)^4 e^{-s|k|}.                    \tag{3}
$$
这是沿真实磁列先取连续极限，之后取一切水平动量。没有把连续结论声称为接近原格截止频率的估计。

## 2　只用正时间核恢复两支质量谱

$(D_0\pm D_s)/\sqrt2$ 的时间反射正性先用原格位移，取膜极限，在严格正时间间隔上传入。也可用两份低点校准。沿 $x$ 的复平面波先截大区间、二次型除以区间长度，再去截断，指数尾给每个 $k$ 的 Hankel 正性。用[线谱第 2 节](irlinespectrum.md)得正 Laplace 测度 $\mu_{\pm,k}$。由同壁上盖及膜指数赔率，
$$
   |(K_s\pm J_s)_k(t)|\le C t^{-5} e^{-ct/s}.
$$
因此 $\mu_{\pm,k}([0,M])\le C M^5$，谱底统一不低于 $c/s$。测度随 $k$ 模糊连续，由紧性、指数测试和唯一性。

给出从时间谱到 (1) 的简证，以免假定分离位移已在整张壁上有无接触项的场。对 $C=K_s\pm J_s$ 在 $t>0$ 用旋转关系 $t\partial_x C=x\partial_t C$，得到
$$
       kt C_k=\partial_k\partial_t C_k,\qquad
          (k\partial_E+E\partial_k)\,[d\mu_{\pm,k}(E)\,dk]=0 .       \tag{4}
$$
第二步视为分布，先对 $k$ 作紧支测试，用支在正半轴的多项式增长分布的 Laplace 唯一性（加入任意正阻尼后即为 Fourier 唯一性）。这个无散度向量场的流是双曲转动，故乘积记号中的联合测度沿流不变，对紧支光滑测试沿流微分即可。每条轨道必须始终留在 $E\ge c/s$，所以只含 $E^2-k^2\ge(c/s)^2$ 的未来类时轨道。换 $E=m\cosh u,\ k=m\sinh u$，流为 $u$ 平移，测度只能是 $d\rho_\pm(m)\,du$。以 $du=dk/E$ 并用连续性得到每个 $k$ 的 (1)。质量上盖取 $k=0$。无需选定同壁核在零距离的延拓。

## 3　从穿越虚轴到精确和式

由[因果禁区](ecausal.md)，对任意实 $x$ 用
$$
                     J_s(z,x)=j_s\big(\sqrt{z^2+x^2}\big).
$$
平方根的选取因偶性无关，零点亦无分支，$|\Im z|<s$ 时根落在允许域。当 $z$ 留在紧集而 $|x|$ 趋大，根的实部绝对值至少 $|x|/2$，故可在这条带内对 $x$ 作 Fourier 积分。于是 $(J_s)_k(z)$ 偶且在该带全纯。两侧由 (1) 在右、左半面分别给出 $\int e^{\mp zE}\,d\nu_k$。在虚轴 $|u|<s$ 比较边值即得分布式
$$
                      \int\sin(uE)\,d\nu_k(E)=0 .                   \tag{5}
$$
对 $u$ 求导得 (2) 首行。为识别积分常数，令 $G(z)=\int e^{-zE}d\nu_k/E$，$\Re z>0$。则 $G'=-(J_s)_k$，故 $G$ 穿过同一段，且 $G(z)+G(-z)=2G(0)$。沿实轴由无穷积回得 $2G(0)=\widehat J_s(k)$。取虚轴边值及 Fourier 测试即第二行。

(2) 也可逐行对偶整函数 $q$ 使用，只需指数型至多 $s$、复平面有多项式乘 $e^{s|\Im z|}$ 的上盖，且实轴上分别衰减 $O((1+|E|)^{-6-\delta})$、$O((1+|E|)^{-4-\delta})$，$\delta>0$。先换为 $q((1-\epsilon)E)$，再乘一个实偶 Schwartz 函数 $\phi(\epsilon E)$，$\phi(0)=1$，其 Fourier 支撑在 $(-s/2,s/2)$ 内。所得函数满足初始条件，Fourier 支撑可用复平移直接验证，因 $\phi$ 在水平线快速下降并至多付其指数型。最后用能量谱增长和支配收敛。特别这一步保留了端点为 $s$ 的指数型。

## 4　定量变号与动量上盖

$\nu_0$ 非零，由 $(J_s)_0(t)>0$。于是对每个 $k$，$\nu_k$ 亦非零，由 (1) 的可逆换元。将其作奇延拓，(5) 给出了谱缺口 $(-s,s)$。用 Eremenko 与 Novikov 的 [Oscillation of Fourier Integrals with a spectral gap，第 1 定理](https://www.math.purdue.edu/~eremenko/dvi/novik1011.pdf)，权取 $\omega(E)=\log(2+|E|)$，一致连续、对 $(1+E^2)^{-1}$ 可积，指数阻尼取充分大次即压住五次谱增长。故在正半轴上，以该文的测度变号数计，
$$
        \liminf_{M\to\infty}
           \frac{N_{[0,M)}(\rho_+-\rho_-)}M\ \ge\ \frac{s}{\pi}.      \tag{6}
$$
这里只需 $k=0$ 的结论，乘以正权不变号。这限制的是两支实际谱之差，未声称两支分别是离散谱或存在交替粒子塔。

最后 $\widehat J_s(k)\ge0$ 由中面反射正性。将下位移减双壁均值，其镜像是上位移，故 $J_s$ 为正定核。对 $L=|k|>5/s$，令 $\operatorname{sinc} z=\sin z/z$，取
$$
     q_L(E)=\operatorname{sinc}^5(E/L)
             \frac{\cos((s-5/L)\sqrt{E^2-L^2})}{\cosh(sL-5)} .        \tag{7}
$$
余弦消掉平方根的分支，$|\Im\sqrt{z^2-L^2}|\le|\Im z|+L$，故满足上节第二行的类型和衰减条件。$q_L(0)=1$，在谱上 $E\ge L$，故
$$
    |\widehat J_s(k)|\le
        \frac{2 L^5}{\cosh(s L-5)}\int_{[L,\infty)} E^{-6}\,d\mu_k(E)
                       \le C L^4 e^{-sL}.
$$
最后用五次增长逐二幂档相加。其余频率由 $B(s)\asymp s^{-4}$。同一测试还可在 $k=0$ 时将 $L$ 取为假定的膜谱下界，见[质量限制](emass.md)。
