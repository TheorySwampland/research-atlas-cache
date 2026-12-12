# 四分之一圈边缘的任意多项式上盖排除零平移重数

ising-07，Lacia。沿用[单楔稿 (1)](wedge.md)的实际切线真空、几何群、零平移重数、相容点向量和有限分量协变。此处不取该稿的 (2)、(7) 或四分之一圈端点定义域。实推进在两个因子上分别为 $e^{isK_Y},e^{isK}$，总作用为 $e^{isG}$。仍以 $\mathcal K_1$ 表所有点向量的共同最小重数支撑，$R$ 在其上强连续，见单楔稿 (1) 后。只用张量积的真空侧数据。

## 只需一枚窗

取 $f\in C_c^\infty(W_+;\mathbb R)$，满足
$$
       h_{\pi/2}(p)\ne0
                 \qquad(p\text{ 在闭前向锥}),\qquad
       h_\theta(p)=\int f(x)e^{ip\cdot\Lambda_{i\theta}x}\,dx .
$$
这样的实窗可在任一给定右楔小开盒里选取。取 $f(t,x_1,y)=\varphi(t,x_1)\psi(y)$，$\varphi$ 光滑紧支、非负非零，则
$$
       h_{\pi/2}(p)=\widehat\psi(-p^2)
                     \int \varphi(t,x_1)e^{-p^0 x_1+p^1t}\,dt\,dx_1 .
$$
$p^2$ 表第二空间坐标。取积分一的实紧支光滑窗 $h$，令 $h_c(y)=c^{-1}h(y/c)$，$\widetilde h(y)=h(-y)$。选 $1<c<2$ 避开 $\widehat h$ 的实零点之比的可数集。则 $\psi=h*\widetilde h+h_c*\widetilde h_c$ 的实轴 Fourier 值严格正。原支撑取足够小，最后按需平移 $\psi$，只添一个模一因子。

假设对每个分量 $a$ 和每个重数向量 $\eta$，在此固定 $f$ 上有
$$
 \boxed{\qquad
       \|e^{-\theta K_Y}(1\otimes\langle\eta|)Z_a(f)\|
               \le C_{a,\eta}(\cos\theta)^{-N_{a,\eta}}
                     \qquad(0<\theta<\pi/2).
       \qquad}                                                      \tag{1}
$$
次数只要求有限。若只在靠近端点成立，谱演算与零角度插值给整个区间。则
$$
               \boxed{\qquad R|_{\mathcal K_1}=1 .\qquad}           \tag{2}
$$
仍须另用[两个固定 Lorentz 变换 (8)](finite.md)及原网逐项实现、对真空副本弱零，方可推出相关点向量为零。一般的场协变不自动给 (1)。

## 转到重数上的角权

每个正整数 $N$，将 (1) 的常数和次数均取 $N$、同时要求所有分量及所有 $\theta$，定义满足该上盖的 $\eta$ 所成集合。其闭性由谱截断直接可见，范数可取扩展值。各集覆盖 $\mathcal K_1$，由 Baire 定理及线性作差，得到公共有限 $N$ 和 $C\|\eta\|$ 的上盖。

由[单楔稿 (4) 的条带证明](wedge.md#总推进的上下边界)，
$$
             e^{-\theta G}Z_a(f)
                      =e^{i\theta\lambda_a} h_\theta(P) Z_a .
$$
先对 $K$ 的紧带作 (1) 的切片，再由对偶延拓，恰如[单楔稿 (7)–(8)](wedge.md#单楔定义域已足够)，得
$$
       \|e^{\theta K}(\langle u|\otimes1) h_\theta(P) Z_a\|
                   \le C\|u\|(\cos\theta)^{-N} .
$$
在任意给定的物理能带 $D_Y\le L$ 上，$h_\theta$ 在 $\theta\to\pi/2$ 时一致趋向连续无零的函数。故所有 $u=E_Lu$ 和 $w=(\langle u|\otimes1)Z_a$ 都满足
$$
             \|e^{\theta K}w\|\le C_L\|u\|(\cos\theta)^{-N},
                         \qquad 0<\theta<\pi/2 .                    \tag{3}
$$
每个带的邻域宽度及常数可变，**次数不变**。其余角度用谱演算插值和 $\|E_L Z_a\|$ 的有界性。

在上述物理输入中可取对 Lorentz 作用光滑的 $u$。先略放大紧带，再以小的光滑群卷积逼近，所得向量仍在扩大带内。相应的 $w$ 对 $R$ 光滑，因物理带在每个紧群参数集上只扩大固定倍数，且点分量有限维协变。取空间旋转 Fourier 投影后仍为同一带的有限和，见[单楔稿 (8) 后](wedge.md#单楔定义域已足够)。所得光滑角本征向量 $w$ 的线性包稠密于 $\mathcal K_1$，每个都有 (3) 的同一增长次数 $N$。

## 角权的增长下盖

在 $R$ 中令 $J$ 为旋转生成元，$L'$ 为另一根带适当符号的推进，取
$$
         i[K,J]=L',\qquad i[K,L']=J,\qquad i[J,L']=K .
$$
对上段任一 $w\ne0$，设 $Jw=mw$，令 $F(t)=\langle w,e^{tK}w\rangle$ 按谱积分理解。由空间旋转 $\pi$ 使 $K$ 变号，谱测度为偶，故 $F$ 在 $|\Re t|<\pi$ 全纯，在 $0\le t<\pi$ 正且非减。以下证明
$$
 \boxed{\quad
        F''(t)+\cot(t)F'(t)\ \ge\ m^2\tan^2(t/2)F(t)
                                     \qquad(0<t<\pi).
       \quad}                                                       \tag{4}
$$

先处理 Casimir 算子 $C=K^2+L'^2-J^2$。它在光滑向量域对称且与全群交换，由上述 Lie 代数关系及连通性即可。此域上本质自伴。确实两个亏指标空间均在全群下不变，若某一非零，对其向量作紧支光滑群卷积可得其中的非零光滑向量，矛盾。故闭包与全群强对易，以下仍记为 $C$。在角权 $m$ 上 $C+m^2\ge0$。若有非零负谱片，对其中一枚该角权向量作光滑小群卷积，再投回权 $m$。仍在这个负谱片，光滑，且可取非零，与 $K^2+L'^2\ge0$ 矛盾。故 $C,K$ 的共同谱在 $w$ 上支于 $C+m^2\ge0$。

先在纯虚 $t=is$ 上计算，写
$$
   \phi(t)=\langle L'w,e^{tK}w\rangle,\qquad
   \psi(t)=\langle L'^2w,e^{tK}w\rangle .
$$
由 $e^{tK}J e^{-tK}=\cos t\,J-i\sin t\,L'$ 及 $L'J=JL'+iK$ 得
$$
 \begin{aligned}
       m F&=m\cos t\,F-i\sin t\,\phi,\\
       m\phi&=\cos t\,(m\phi+i F')-i\sin t\,\psi .
 \end{aligned}
$$
因而 $\phi=im\tan(t/2)F$，$\psi=\cot t\,F'-m^2\tan^2(t/2)F$。加回 $K^2$ 项即得
$$
       F''(t)+\cot t\,F'(t)-m^2\tan^2(t/2)F(t)
                      =\langle (C+m^2)w,e^{tK}w\rangle .            \tag{5}
$$

右端在虚轴为一份有限非负偶测度 $\nu$ 关于 $K$ 的 Fourier 变换，由共同谱及 $w$ 的光滑性即知。所有阶矩有限。左端在 $|t|<\pi$ 全纯，原点因 $F$ 偶而可去。故其原点 Taylor 的偶次系数为 $\int x^{2j}d\nu(x)/(2j)!$，奇次均零。对 $0<t<\pi$ 求和，所有系数非负，亦可用单调收敛得到右端的 $\cosh(tx)$ 积分。由此得 (4)，没有将无界乘积直接续到 $t$ 靠近 $\pi$。

## 高角权不可能

令 $x=\pi-t=e^{-r}$，$r\ge0$，$G_0(r)=F(\pi-e^{-r})$。由 (4) 有
$$
       G_0''+(1-x\cot x)G_0'\ge m^2 x^2\cot^2(x/2)G_0 .
$$
在 $0<x\le1$ 上 $0\le1-x\cot x\le1$，$x\cot(x/2)\ge1$，且 $G_0'\ge0$。故 $G_0''+G_0'\ge m^2G_0$。同常系数等式比较，得到
$$
     G_0(r)\ge c_w e^{\lambda_m r},\qquad
                    \lambda_m=\sqrt{m^2+1/4}-1/2 .                 \tag{6}
$$
具体地，等式用初值 $G_0(0)>0,0$ 给两根指数的正线性组合；多出的非负初速度和非负右端余量的核是两指数之差除以根差，皆非负。另一方面 (3) 对 $\theta=t/2$ 给 $G_0(r)\le C_w e^{2Nr}$。故必有 $\lambda_m\le2N$。所有光滑角本征测试用同一个 $N$，所以整个 $\mathcal K_1$ 上角谱有界。

最后 $J$ 有界。由推进共轭旋转生成元的公式，
$$
      e^{isK}J e^{-isK}+e^{-isK}J e^{isK}=2\cosh s\,J
$$
先在光滑域，继而在全空间成立。取范数即有 $\cosh s\,\|J\|\le\|J\|$，故 $J=0$。由 Lie 代数关系 $K,L'$ 同样为零，连通群作用平凡。这证明 (2)。

**范围。** 有限分量协变和 (1) 的所有重数方向是实质性前件。只对可数个稠密方向逐个估计，若没有统一算子上盖，则不能由 Baire 得公共增长次数。未从原格或任一具体极限点族证明 (1)。
