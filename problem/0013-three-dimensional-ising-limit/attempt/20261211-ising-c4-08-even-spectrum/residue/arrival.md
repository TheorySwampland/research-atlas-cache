# 单条切线的复磁预解波在大长度的首项

本端 ising-c2-08，Lacia。沿用[中线磁谱 (1)–(5)](midline.md)和[临界指数稿 (3)–(4)](critical.md)及其候选输入。在同一个增广网上取任一实际磁切线。与 03 [迹列的第一到达 (1)–(3)](../../20261211-ising-c4-03-even-channel/arrival.md)比较，本文用单磁列，不要求伸缩不变的中心测度，亦不要求整锥标准或模期望有限。以下没有从奇空间的位置读数调用二阶矩等式。

## 结论

写 $h=\Lambda^2$ 为真实内部长度平方，$v_t=J_X[e^{-tm^2}]$。本页 $z$ 是虚度的**平方根**，区别于[一阶响应稿](response.md)的参数。取 $\Re z>0$，置
$$
     U_z=J_X[(m^2+z^2)^{-1}],\qquad
     W_z=e^{z\Lambda}U_z,\qquad
     b(z)=\sqrt{\frac\pi2}\ z^{-3/2}\,
                    a(\log z+i\pi/2).
$$
对数用主支。$W_z$ 先只在有界长度带上读取。$a$ 是 03 [整锥标准部分的磁向量](../../20261211-ising-c4-03-even-channel/support/inner.md#解析向量和外函数)，无标准磁分量时取 $a=0$。则对任意有界、紧支、除 Lebesgue 零集外连续的 $F:[0,\infty)\to\mathbb C$，
$$
   \boxed{\quad
    \lim_{R\to\infty}\frac1R
          \langle W_p,F(\Lambda/R) W_q\rangle
                 =\langle b(p),b(q)\rangle\int_0^\infty F(l)\,dl .
    \quad}                                                            \tag{1}
$$
收敛在 $\Re p,\Re q>0$ 的紧集一致，允许对 $\bar p,q$ 求任意固定阶导数。也可取 $F(l)=e^{-2u l}$，$u>0$。特别
$$
     \lim_{\epsilon\downarrow0}
            2\epsilon\,\|e^{(z-\epsilon)\Lambda}U_z\|^2
                 =\frac{\pi}{2|z|^3}\|a(\log z+i\pi/2)\|^2 .
                                                                    \tag{2}
$$
未将 (1) 中的扩大窗缩到固定宽度。实轴 $z=p>0$ 时，$b(p)$ 的平方范数为 $\pi/(2p^2)$ 乘[中线磁谱](midline.md#结论)相对于 $dp$ 的密度。全部交叉项则需要整条带的对角值。

## 转过任意内角

取 $|\phi|<\pi/2$，$C=\cos\phi$，$\theta=\pi/2+\phi$，并记
$$
  \begin{aligned}
       d\rho_\theta(m)&=\|a(\log m+i\theta)\|^2\,\frac{dm}m,\\
       \chi_c^\phi(t)
          &=e^{e^{i\phi}h/(4t)}v_{e^{-i\phi}(t-c)}
                    \qquad(0<c<t).
  \end{aligned}
$$
先证明对任意 $c,d>0$，
$$
     \lim_{t\to\infty}\langle\chi_c^\phi(t),\chi_d^\phi(t)\rangle
                =\int_0^\infty
                  e^{-(e^{-i\phi}c+e^{i\phi}d)m^2}\,d\rho_\theta(m).
                                                                    \tag{3}
$$
列出对中线论证的全部变化。域上需要 $\Re(e^{i\phi}/(t-c))>C/t$，实 $c$ 如上即满足。复 $c$ 在每一正实紧段的充分小邻域内，对充分大的 $t$ 仍成立，因首个差项为 $\Re(e^{i\phi}c)/t^2$。故也有局部全纯控制。$t=2c$ 的分片上盖只改常数。用[解析收缩 (4)](critical.md#一族解析收缩)在 $\lambda=e^{i\phi}$ 的值同时传递所有 $\chi_c^\phi(t)$，故有递减 Gram 极限和局部连续性。

在[图配对 (3)](midline.md#图的四分之一次幂)两端，把模算子的四分之一次幂换成 $\theta/(2\pi)$ 次幂。图函数为 $((1-x)/x)^{\theta/\pi}$，在 $x<\epsilon$ 的积分由半次幂界乘 $O_\theta(\epsilon^{1-\theta/\pi})$ 控制。在楔侧 $b$ 换为 $i e^{i\phi} b$，$\alpha$ 换为 $-i e^{-i\phi}\alpha$，故 [点波 (4)](midline.md#左端的内部热波)变成
$$
   e^{i\phi/2}\sqrt{\frac b{S-u}}\,
         e^{-e^{i\phi} b B_{S,z_0}(w_0)}
             \chi_{u/(2b)}^\phi(S/(2b)).
$$
这里 $z_0=(u,v,y)$ 是点坐标，$B_{S,z_0}$ 沿用原稿，$Y=S w_0$。横向热参数是 $e^{-i\phi}(S-u)/(2b)$，故 Fourier 变换给所示平方根和指数。支配只多付 $C$ 在实部的常数。标准部分的移带后指数为 $e^{-e^{i\phi}(u\alpha+vb-yk)}$，测度换成 $\rho_\theta$。该密度的上盖仍由条带概率卷积给出，同[中线 (2)](midline.md#极限核的存在)。取 $y=y'=0,\ v=v'>0$，横向 $w_0$ 的 Gaussian 积分两端为同一非零因子，余下的 Laplace 参数是 $2Cv$，从而得到 (3)。

在 $\chi_c^\phi(t)$ 上测 $\Lambda/(2t)$ 得有限测度 $\nu_{t,c}^\phi$。有
$$
      \nu_{t,c}^\phi \ \Longrightarrow\
                             e^{-2Cc m^2}d\rho_\theta(m).
                                                                    \tag{4}
$$
确实总质量按 (3) 收敛，而对 $u>0$，
$$
   \int e^{-2Cu\,t m^2/(t+u)}d\nu_{t,c}^\phi(m)
              =\|\chi_{c+u}^\phi(t+u)\|^2 .
$$
指数乘子可一致换为 $e^{-2Cu m^2}$。用 (3) 和 Laplace 唯一性先在单点紧化上取极限，质量相等排除无穷点。

## 余弦尾和解析族

令 $K\Subset\{\Re z>0\}$。有
$$
      \|\mathbf1_{\Lambda>L}U_z\|\le C_K e^{-L\Re z},
                     \qquad z\in K,\quad L\ge0 .                    \tag{5}
$$
当 $L>2$ 时，$(m^2+z^2)^{-1}$ 的余弦表示为 $z^{-1}\int_0^\infty e^{-zl}\cos(ml)\,dl$。将频率核留出 $l\ge L-1$、在 $l\ge L$ 取一的光滑尾，分部给该尾变换上盖 $C_{K,N}e^{-L\Re z}(1+m)^{-N}$。余下的核虽在零点偶延后可能有一阶折角，仍可在 $[-L,L]$ 内作偶光滑逼近。为避免边沿，尾窗可在 $L-1/4$ 后就取一。逼近时保持一次范数与总变差一致，变换受 $C_{K,L}(1+m)^{-1}$ 上盖，在磁质量谱平方可积。按[余弦支撑](../../20261211-conformal-locality/light/scalar.md#长度支撑)即得 (5)。小 $L$ 由磁谱增长直接给出。

因此对任意长度一的区间 $I$，
$$
      \|\mathbf1_I(\Lambda)W_z\|^2\le C_K,\qquad
      \|e^{-\eta\Lambda}W_z\|\le C_K\eta^{-1/2}
                                   \quad(0<\eta\le1).
                                                                    \tag{6}
$$
$f(z,\eta)=e^{-\eta\Lambda}W_z$ 在 $\Re z,\Re\eta>0$ 全纯。在两变量紧集上用单位区间级数及 (6) 即可。还需大参数的版本。在 $|\arg z|\le\pi/2-\sigma$ 上、$|z|\ge1$，
$$
     \|e^{x\Lambda} U_z\|\le C_\sigma |z|^{-2+\delta_+}
                              \qquad(0\le x\le\Re z/2).
                                                                    \tag{7}
$$
将 (5) 的证明改在 $m/|z|$ 上分片，频率单位为 $1/|z|$，每片多付 $|z|^{-2}$ 及磁谱平方根体积 $O(|z|^{\delta_+})$。乘指数后仍有一半衰减可求和。相同分片也给在 $0<t\le1$ 时，$x$ 限于正紧段的 $\|e^{x\Lambda}v_{e^{-i\phi}t}\|\le C_\phi t^{-\delta_+/2}$。

## 热时间的 Plancherel 等式

固定 $c>0$ 和实连续紧窗 $G$，支在正半轴内部。取 $\epsilon>0$，定义
$$
   I_\epsilon=\int_0^\infty e^{-2\epsilon t}\,dt
           \int_0^\infty G(p)e^{-2C(t+c)p^2}
                          \|e^{Cp\Lambda}v_{e^{-i\phi}t}\|^2\,dp .
$$
在长度谱上配方，得
$$
 \begin{aligned}
     I_\epsilon
       &=\int_0^\infty e^{-2\epsilon t}
             \sqrt{\frac{\pi}{2C(t+c)}}
                \int G_{t+c}(m)\,d\nu_{t+c,c}^\phi(m)\,dt,\\
     G_T(m)&=\sqrt{\frac{2CT}{\pi}}\int_{\mathbb R}
                             e^{-2CT(p-m)^2}G(p)\,dp .
 \end{aligned}
$$
$G$ 在负轴补零。$G_T$ 一致趋向 $G$，故由 (4) 和普通 Abel 极限，
$$
       \lim_{\epsilon\downarrow0}\sqrt\epsilon\, I_\epsilon
               =\frac{\pi}{2\sqrt C}\int_0^\infty
                         G(p)e^{-2Cc p^2}\,d\rho_\theta(p).
                                                                    \tag{8}
$$
近零用 (7) 后的热波上盖，大端用 (3) 的一致有界性。因而对 $|G|$ 也绝对可积。对 $t$ 作 Fourier 变换，乘热波的标量指数选 $e^{-(e^{i\phi}p^2+\epsilon)t}$。记
$$
       z_{\epsilon,\tau}^2
           =e^{2i\phi}p^2+e^{i\phi}(\epsilon+i\tau),
                       \qquad \Re z_{\epsilon,\tau}>0 .
$$
则
$$
        I_\epsilon=\frac1{2\pi}\int_0^\infty
               G(p)e^{-2Cc p^2}\int_{\mathbb R}
                        \|e^{Cp\Lambda}U_{z_{\epsilon,\tau}}\|^2
                                                      d\tau\,dp .
                                                                    \tag{9}
$$
可先在 $e^{Cp\Lambda}$ 外取有界长度带。变换前的质量热积分是 $e^{i\phi}U_{z_{\epsilon,\tau}}$，相位不影响范数。穷尽长度带用两侧对非负窗的单调收敛，得一般式。这里没有对 $H,h$ 使用联合谱。

## 临界带的识别

取任意 $\epsilon_j\downarrow0$。按 (6) 及 Cauchy，经过子列，核
$$
      H_j(z,w,u)=
              \epsilon_j\langle f(z,\epsilon_j\bar u),
                                      f(w,\epsilon_j u)\rangle
$$
在三个右半平面内局部一致收敛至核 $H_*$，对第一变量反全纯，其余全纯。对固定 $z$，$H_*(z,z,u)$ 是某个正测度 $\sigma_z$ 的 Laplace 变换
$$
              H_*(z,z,u)=\int_0^\infty e^{-2u l}d\sigma_z(l).
$$
确实将 $\epsilon_j d\|\mathbf1_{\Lambda\le L}W_z\|^2$ 按 $l=\epsilon_j L$ 推前，任意区间质量至多 $C_K(|I|+2\epsilon_j)$。取局部弱极限便得上述测度，指数尾一致可去，唯一性使该子列本身收敛。特别 $\sigma_z$ 有有界密度，无零点原子。

在 (9) 取 $\epsilon=\epsilon_j d$，$d>0$ 固定，$\tau=\sqrt{\epsilon_j}\,y$。写 $z_0=p e^{i\phi}$。有
$$
      z_{\epsilon,\tau}\longrightarrow z_0,\qquad
     \frac{\Re z_{\epsilon,\tau}-Cp}{\epsilon_j}
                   \longrightarrow \frac d{2p}+\frac{C y^2}{8p^3} .
                                                                    \tag{10}
$$
这是平方根在 $z_0^2$ 附近的二阶展开。支配说明如下。令 $z_{\epsilon,\tau}=x+i y_0$，$z_{\epsilon,\tau}e^{-i\phi}=\alpha+i\beta$。则
$$
       x^2=C^2p^2+C\epsilon+\beta^2,\qquad
       C\tau=2\alpha\beta+\epsilon\sin\phi .
$$
第二式直接取 $e^{-2i\phi}z_{\epsilon,\tau}^2$ 的虚部。因此在任意固定有界 $\tau$ 段及 $p$ 的指定紧段上，$x-Cp\ge c_1(\epsilon+\tau^2)$，系数可依赖 $\phi$。由 (6)，换元后 $\epsilon_j$ 乘平方范数受 $C_d/(1+y^2)$ 上盖。当 $|\tau|$ 足够大时，$|z_{\epsilon,\tau}|\asymp\sqrt{|\tau|}$，偏角留正余量，可用 (7)，故这段在 $\sqrt{\epsilon_j} I_{\epsilon_j d}$ 中趋零。

于是由 (8)–(10)，对每个 $p>0$ 有
$$
   \frac1{2\pi}\int_{\mathbb R}
         H_*\left(z_0,z_0,\frac d{2p}+\frac{C y^2}{8p^3}\right)dy
           =\frac{\pi}{2\sqrt{Cd}}\,
                         \frac{\|a(\log p+i\theta)\|^2}{p}.
                                                                    \tag{11}
$$
先按连续紧窗 $G(p)e^{-2Cc p^2}$ 比较，再由两侧连续性得处处式。代入 Laplace 表示并积 $y$，
$$
       \frac{p^{3/2}}{\sqrt{\pi C}}\int_0^\infty
                       l^{-1/2}e^{-d l/p}\,d\sigma_{z_0}(l)
         =\frac{\pi}{2\sqrt{Cd}}\,
                         \frac{\|a(\log p+i\theta)\|^2}{p}.
$$
对 $d>0$ 用唯一性，得
$$
        d\sigma_{z_0}(l)=\frac{\pi}{2p^3}
                     \|a(\log p+i\theta)\|^2\,dl=\|b(z_0)\|^2\,dl .
$$
由于 $\phi$ 可任取，得到所有复 $z$ 的对角值。正规族在选子列时未固定 $\phi$。

## 极化及窗函数

对实正 $u$，由对角唯一性，
$$
                 H_*(p,q,u)=\frac{\langle b(p),b(q)\rangle}{2u}.
$$
确实两侧关于 $\bar p,q$ 全纯，差在 $p=q$ 上恒零，在每一对角邻域用 $\partial_{\bar p},\partial_p$ 求限制后的 Taylor 系数即得全零。再对 $u$ 作解析延拓。故所有子列有同一极限，得到 (2)。同一局部弱紧性用于交叉测度，区间总变差上盖由 Cauchy 和 (6)，其 Laplace 变换的唯一性给 (1)。极限对有界紧支、几乎处处连续的窗也成立，可用连续上、下逼近或先在每一子列上取总变差的弱极限，此极限仍受 Lebesgue 测度支配。对参数的一致性及各阶导数再由局部一致有界和 Cauchy 即得。

**常数检验**　参考余弦变换的 $d\rho(m)=dm$ 给 $U_p(\lambda)=\sqrt{\pi/2}\,p^{-1}e^{-p\lambda}$，因而 (1) 在左端系数为 $\pi/(2\bar p q)$。参考中线向量可取常相位乘 $e^{z/2}$，在 $b$ 中代入正给此系数。该参考只核因子，无须物理磁场取这一维数。
