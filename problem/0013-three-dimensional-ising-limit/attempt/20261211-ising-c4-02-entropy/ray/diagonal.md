# 有限整锥期望下的磁压力对角极限

ising-02，Lacia。固定[有限整锥期望 (1)–(9)](cone.md)的一枚三维最近邻、单位耦合、精确临界、零场无限体积自由态实际磁切线 $X$，要求 $k_X(1/2)<\infty$。沿用[整锥标准时的质量坐标](speed.md#用整锥模群平凡化正质量谱)、[截锥模酉 (2)](../loss/limit.md#截锥模酉)、[磁压力核 (1)](../glide/diagonal.md)与各自的候选输入，在同一张网内工作。不假设压力核是测度，也不要求它靠近对角的密度连续。本页为条件推导，待独立复核。

## 分布极限

记 $\rho=\rho_X$，$d\rho(m)=b_0(m)dm$，$J$ 为单磁内部等距嵌入。作用在质量联合测试上的核用实双线性后复化，
$$
 \begin{gathered}
     \mathcal D[\bar f(m)g(n)]
          =\int\overline{f'}g'\,d\rho-\langle\Lambda J f,\Lambda Jg\rangle ,
      \qquad \Delta_m=m^2-n^2,\qquad
     H_X=-\Delta_m^2\mathcal D/(32\pi^2).
 \end{gathered}
$$
对 $\Phi(m,n,v)$ 光滑，支在固定正内紧的两质量带上，对 $v$ 及所有偏导在 $v$ 上迅降，有
$$
  \boxed{\qquad
   \lim_{R\to\infty}R\,H_X[\Phi(m,n,R\Delta_m)]
          =\frac1{8\pi^3}\mathfrak p_X\left[
                         \int_{\mathbb R}\Phi(m,m,v)dv\right].
     \qquad}                                                       \tag{1}
$$
$\mathfrak p_X$ 是如下显式实分布。令 $x=\log m$，$w(x)=e^x b_0(e^x)$，$\varphi(x)=f(e^x)$，并用
$$
  \begin{gathered}
     \nu(h)=\frac{\cosh h}{\pi\sinh^2 h},\qquad
     B(u,v)=u\log(u/v)-u+v,\\
     L\varphi(x)=\int_0^\infty \nu(h)
         [2\varphi(x)-\varphi(x+h)-\varphi(x-h)]dh .
  \end{gathered}
$$
对 $f\in C_c^\infty((0,\infty))$ 有
$$
 \boxed{\begin{aligned}
    \mathfrak p_X[f]
        ={}&\int f(m)a_X(m)\,d\rho(m)
                +\tfrac12\int w(x)L\varphi(x)dx\\
           &+\tfrac12\int\varphi(x)
                    \int_\mathbb R \nu(h)B(w(x),w(x+h))dh\,dx .
 \end{aligned}}                                                     \tag{2}
$$
其中 $a_X$ 是整锥期望稿的非负乘子。最后一项为局部可积非负函数乘测试。第二项的 $Lw$ 只按分布理解。特别若另有 $H_X$ 在对角附近关于 $dm\,dn$ 的连续密度 $h_X$，则
$$
           \mathfrak p_X(dm)=4\pi^3 h_X(m,m)\,dm/m
$$
在正轴上成立，与[连续密度的整锥期望 (5)](../glide/vertical.md#仅在相对对角附近有密度时)的常数一致。式 (1) 的测试不允许沿对角随 $R$ 额外振荡，故没有给出窄带稿中对全部测试的一致小量。

## 逐内部波的模期望

用真实伸缩平凡化的正质量坐标 $L^2(dm;\mathcal N)$，记
$$
       D_m=-i(m\partial_m+1/2),\quad
       B_0=-ib\partial_b,\qquad D_k=-i(k\partial_k+1/2).
$$
真实整锥模生成元在 $M>0$ 为 $D=B_0+D_k+D_m$，外部测度 $db\,dk/b$。内部单磁波 $v=Jf$，$f$ 光滑紧支于正质量轴，允许复值。由[单磁半阶正则性 (6)](speed.md#单磁波的半阶正则性)，$v(m)=u(m)f(m)$，$u\in H^{1/2}_{\rm loc}(dm;\mathcal N)$，$\|u(m)\|^2=b_0(m)$。因此 $v$ 在 $|D_m|^{1/2}$ 的域。另由磁质量的偶 Fourier 支撑，$J f$ 与 $J(e^{-it m^2}f)$ 在 $\Lambda$ 的任意有限幂域，范数对紧参数及固定支撑测试有有限阶半范数上盖。只须作 Fourier 环分解，见[质量窗 (7)](transfer.md#逐个质量窗的上盖)。

对于 $t>0$，有
$$
   \boxed{\quad
      D_t[v]:=t\|Mv\|^2-\frac{\|\Lambda e^{-itM^2}v\|^2}{4t}
               \ \uparrow\ \langle v,D_m v\rangle \qquad(t\to\infty).
           \quad}                                                  \tag{3}
$$
右侧按型。取任一外波 $\chi(b,k)$ 光滑紧支在 $b>0$，写 $\Psi=\chi v$。按截锥模酉稿 (2) 用 $4ab=M^2+k^2,\ Q=b(Y^2+\Lambda^2),\ Y=i\partial_k$ 计算 $K(C_s)$，得到
$$
 \begin{aligned}
   \langle\Psi,K(C_s)\Psi\rangle
       ={}&\left(\langle\chi,(B_0+D_k)\chi\rangle-
                   \frac{\|\sqrt b\,Y\chi\|^2}{s}\right)\|v\|^2\\
          &+\int |\chi(b,k)|^2 D_{s/(4b)}[v]\frac{db\,dk}{b}.
 \end{aligned}                                                      \tag{4}
$$
具体在 $e^{-isa}\Psi$ 上取 $B_0-Q/s$。推进微分给 $+s a$，$Y$ 项中新增的 $s k/(2b)$ 消去横动量平方，交叉项为 $-\Re\langle Y\chi,k\chi\rangle=\langle\chi,D_k\chi\rangle$。内部正剩 (3) 的表达式。各固定 $s$ 时 $e^{-isa}\Psi$ 在两算子共同域，故可从模酉直接微分。整锥期望在 $\Psi$ 上有限，截锥图递增和预解单调给 (4) 随 $s$ 非降且收敛到 $\langle\Psi,D\Psi\rangle$，参见[截锥预解](../charge.md#域与极限)。

比较 $s_1<s_2$。取 $\chi$ 为 $b$ 窗乘横动量单位波，后者放宽到使 $Y$ 范数趋零，再把 $b$ 窗集中到一个固定正值。$D_t[v]$ 连续，故从差式得到它随 $t$ 非降。同法与整锥期望比较得到 $D_t[v]\le\langle v,D_m v\rangle$。回到任一固定非零 $\chi$ 直接送 $s\to\infty$，用单调收敛得 (3)。这里未把高频极限与可变的外波同时取。

## 对角支撑

对正紧质量测试 $f$，$f_t(m)=e^{-it m^2}f(m)$。当 $f,g$ 是实时，展开参考导数得
$$
 \begin{split}
   \frac{\mathcal D[\overline{f_t}g_t]}{4t}
    = D_t[Jf,Jg]+\frac i2\int m(fg'-f'g)d\rho
                                +\frac1{4t}\int f'g'd\rho .
 \end{split}                                                       \tag{5}
$$
右侧首项为 (3) 的 Hermitian 极化。用 $\|u(m)\|^2=b_0(m)$ 和 $D_m$ 的一阶导数式，
$$
   \langle J f,D_m Jg\rangle
              +\frac i2\int m(fg'-f'g)d\rho
                  =\mathfrak p_X[f g].
                                                                    \tag{6}
$$
此处先定义右侧为实分布，稍后证明 (2)。对光滑 $u$，左边等于 $\int m f g\Im\langle u,u'\rangle dm$。一般 $u$ 在两窗附近作 $H^{1/2}$ 光滑逼近，所有一阶微分配对按 $H^{1/2},H^{-1/2}$ 收敛。故极限只依赖乘积，可取一槽在另一槽的支撑处为一来定义分布。由实结构，$\mathcal D$ 是实对称核。于是 (3)–(6) 给
$$
     \lim_{t\to\pm\infty}
       \frac1{|t|}\mathcal D[e^{it\Delta_m}f(m)g(n)]
                            =4\mathfrak p_X[f g].
                                                                    \tag{7}
$$
复测试按双线性延拓。对 $|t|\ge1$，(3) 中用 $D_1[v]$ 和极限夹逼，再取有限次极化，得 (7) 左侧的一致有限阶半范数界。$|t|\le1$ 时不除以 $|t|$ 有同一类界。于是对每枚联合光滑紧窗 $\Psi$，
$$
              |\mathcal D[e^{it\Delta_m}\Psi]|
                       \le C(1+|t|)\|\Psi\|_{C^N},
$$
$N$ 固定依赖支撑。确实在较大紧盒中展开两变量 Fourier 级数，单槽半范数按频率只有多项式增长。式 (7) 也延至这样的联合测试，右侧把 $\Psi$ 限到普通对角上。

对 $\Phi(m,n,v)$ 在 $v$ 用 $\widehat\Phi(\xi)=\int e^{-iv\xi}\Phi(v)dv$，则
$$
 \begin{aligned}
  R\,H_X[\Phi(m,n,R\Delta_m)]
      &=\frac1{32\pi^2 R}\int
             \mathcal D[e^{iR\xi\Delta_m}
                    \partial_\xi^2\widehat\Phi(m,n,\xi)]\frac{d\xi}{2\pi}.
 \end{aligned}
$$
按上述上盖支配收敛，$|\xi|$ 的二阶导数为 $2\delta_0$，得 (1)。

## 与原始质量密度对照

由[整锥期望稿 (9)](cone.md#真实图超出单磁图的部分)，在单磁波上真实模期望与比较模期望的差为 $a_X$ 乘法。为明确域，取实 $f$ 和任一单位外波 $\chi$ 如 (4)。$\chi Jf$ 的 $a_X$ 型有限，因 $f$ 有内紧支撑，$e^{-m}a_X(m)d\rho$ 有限且乘子只依赖质量。按该稿 (9) 之后的闭包论证，此时已在 (9) 的有限域内。真实半阶模矩有限。由两份预解的同号比较及 (9) 有限可反向推出比较半阶模矩有限，或直接用下文的质量外函数表示。故从 (6) 的实部扣除 $\int f^2 a_X\,d\rho$，得到比较内部生成元在 $J f$ 的期望。

在 $x=\log m$ 变量，该期望是
$$
          \langle f(e^x)O(e^x), -i\partial_x[f(e^x)O(e^x)]\rangle .
$$
取 $O_\theta(x)=O(e^{x+i\theta})$，局部有 $O_\theta\to O_0$ 于 $H^{1/2}$。这是因为整锥期望稿 (6) 的 $g_0(x,z,\vartheta)$ 在几乎处处的固定速度上有有限半阶谱和负端指数矩，$g_\theta$ 的 Fourier 乘子为 $e^{-\theta\xi}$，故在任取一份合格速度后按半阶范数收敛。除去该稿 $g_\theta$ 中在紧段光滑且不消失的公共因子即可。对 $\varphi(x)=f(e^x)^2$，用 Cauchy–Riemann 方程得
$$
 \begin{aligned}
     \langle f(e^x)O_0, -i\partial_x[f(e^x)O_0]\rangle
       &=\lim_{\theta\downarrow0}\frac1{2\theta}
                \int\varphi(x)\big(w(x)-|O_\theta(x)|^2\big)dx .
 \end{aligned}                                                       \tag{8}
$$
确实对内点高度求导有 $-\partial_\theta |O_\theta|^2=2\Im(\overline{O_\theta}\partial_x O_\theta)$，乘 $\varphi$ 积分后由局部半阶收敛可取边界极限。

应用整锥期望稿 (7) 的 Poisson 分解，此处将 $A_T$ 换为光滑紧支 $\varphi$。第一项的极限为 $\int w L\varphi$，因正负位移合并近零为二阶，大端按 $w$ 的单位对数段积分至多指数 $2\delta_+<1$ 控制。第二项在紧段由该稿 (5) 可积，末项由该稿 (7) 后逐点消去及同一支配趋零。代入 (8) 得 (2) 对平方测试成立。按极化及一槽取截断即得一般测试。这里 $D_1[v]$ 在 (5) 之后的夹逼中表示 $t=1$ 的有限内部式，与比较模生成元的旧记号无关。

## 范围和版本

所用 Git blob 短号为有限整锥期望 3e790156e728、速度 95b6a9d5e6a8、截锥模酉 0182759c439f、压力核 a885f9c466d4、连续密度 2509c6cf56de。式 (1) 可以在压力对角没有普通限制时使用。式 (2) 中 $Lw$ 的符号未定。尚未证明整锥期望总是有限，也未由 (1) 取得所需的非正上界。
