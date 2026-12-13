# 在随能量变化的角带上取壳

取[精确角带 (1)](production-curve.md)、[方向投影 (2)](cross-phase.md)、[逐盒向量 (1)–(4)](time-cell.md)的前提。$g_j$ 用[平移配对 (1)](time-pair.md)选的固定总谱盒。现在在它的内区另取很小的盒
$B_r=\{|P-P_*|_\infty\le r\}$，$P_*=(4\sqrt2,0)$，并置
$$
      \lambda(w)=\tfrac12 b(w)
                 =\operatorname{arsinh}\sqrt{U(w)/(w-1)},\quad
      \lambda_*=\lambda(8),\qquad \delta=r^{3/2}.
$$
$w=P^2/4$。对 $\mathcal D=W_+-W_-$ 限在两枚最低壳，定义
$$
   V^{[j]}_k=\mathcal D\big(g_j(P)e^{ik\theta}\big),\qquad
   \widetilde V_j(z)=
            1_{B_r}(\mathbf Z)\sum_{k\in2\mathbb Z}
                  e^{-ikz+k(\lambda(w)-\lambda_*)} V^{[j]}_k .
 \tag{1}
$$
在向量左侧 $w$ 的函数按真实总谱读取。固定 $r$ 后，在
$|\operatorname{Im}z-\lambda_*|\le\delta$ 且
$\operatorname{Im}z\le\lambda_*-\delta/4$
的部分及至实轴的条带，和在实际空间有界全纯，上盖与 $j$ 无关。因各角系数的范数平方由 $2I_{|k|}/\sqrt w$ 对总谱积分给出，故按[真实右端](production-curve.md)在任一共同严格内带绝对范数收敛，$\|g_j\|_\infty$ 一致有界。这里的 $k$ 为角频，逐盒函数的第三个参数下文另写 $k_y$。

## 逐盒的角估计

固定实纵向 $\theta$，$n=(\cos\theta,\sin\theta)$，令
$$
          z_*=\theta+i\lambda_*,\qquad z_0=z_*-i\delta .
$$
存在与 $r$ 无关的 $h_0>0$，对每个固定 $D_0\ge1$、$r$ 足够小，有一族实际向量 $B_Y(z)$，$Y\in\mathbb Z$，$N=|Y|$，满足
$$
   \boxed{\begin{aligned}
      \widetilde V_j(z)&=\sum_Y B_Y(z)
                                 &&(|z-z_0|\le h_0\delta),\\
      \|B_Y(z)\|&\le C_r(1+j+N)^m e^{-\delta N}
                                 &&(|z-z_0|\le h_0\delta),\\
      \|B_Y(z)\|&\le C_r(1+j+N)^m e^{C_0 D_0\delta N}
                                 &&(|z-z_*|\le D_0\delta).
   \end{aligned}}
 \tag{2}
$$
每个 $B_Y$ 在最后一盘的邻域全纯，最后一行中的 $C_0$ 以及 $h_0$ 是先于 $D_0$、[时间错位](time-match.md)的 $a,C,\epsilon$ 及 $r$ 选取的。常数 $C_r,m$ 可读其它已固定参数。$\mu_0$ 取充分靠近三，可在 $r$ 之后固定。

## 取值公式

用[两壳动量 (2)](vacuum-angle.md)在总动量 $P'$、静心角
$$
                        z+i(\lambda(w')-\lambda_*)
$$
取相对能动量，记为 $(\nu,l,k_y)$，均为 $P',z$ 的解析函数，$w'=(P')^2/4$。令
$p=l-L(P')$。
取[有界源约化](local-polar.md)及[方向稿中除回单壳因子的公式](cross-phase.md#保留一个方向的四体投影)，以 $J_0(P',z)$ 表相应 Jacobian、归一常数和除回的振幅因子的积，连同按 $d\theta/(2\pi)$ 取密度的常数。它在所用小复域全纯有界，因为径向单壳因子在七旁解析且非零。记
$$
         S_Y(P',z)=i k_y Y-N\rho(P',p,\nu).
$$
令 $\Gamma_r$ 为三个 $|P'_d-P_{*,d}|=4r$ 的正向复圆之积。用 $\mathbf Z=(H,\mathbf P)$ 表实际总谱变量。定义
$$
  \boxed{\quad
       B_Y(z)=
       \int_{\Gamma_r}\frac{d^3P'}{(2\pi i)^3}
            J_0(P',z)e^{S_Y(P',z)}
          \frac{1_{B_r}(\mathbf Z)}{\prod_{d=0}^2(P'_d-\mathbf Z_d)}
                         Z_Y(\nu,p,k_y).
         \quad}
 \tag{3}
$$
分母只在分子的支撑内读。$Z_Y$ 自己仍有原来的**实际** $L(P)$ 和归一根指数；引入 $P'$ 只给应代入的参数、相反的根指数及其它全纯因子。式 (3) 在 $P'=\mathbf Z$ 的意义就是取壳，因 $p=l-L(P')$，且分母积分把附加的两份指数相消，留下横向位置相位。严格地，先用支在略大于 $B_r$ 的光滑谱测试配对，保留内外圆的间距。在原可取值区域作复 $P'$ 的 Cauchy 展开，$P$ 的有限阶测试导数只增加系数次数的固定幂，故可在圆内代入 $P'=P$。在实际向量中再取 $1_{B_r}$ 是有界谱乘子，不对硬截断求导。$\nu=0$ 附近的逐盒纵向取值已有[全空间小带](time-cell.md#复纵向上的线性损失)，实 $L(P)$ 的换元和后续复 $p$ 代入因而相容。

## 为什么在复总动量上仍能支付两份指数

在 $|P'-P_*|_\infty\le 4r$ 中用标准无转动 boost。空间相对动量的改变量为 $O(|K'|^2)$，相对能量为 $O(|K'|)$，因为静心相对时间分量为零。在 $z=z_*$ 时
$$
              l=L(P')+O(r^2),\qquad
                 k_y=i\sqrt{U(w')}+O(r^2).
$$
$\rho$ 的两个根因子在一阶抵消 $K'\cdot n$ 与 $\nu$，故
$$
            \rho(P',p,\nu)=\sqrt{9+L(P')^2}-\sqrt{w'}
                                         +O(r^2+3-\mu_0).
$$
这里用 $P'^0/2=\sqrt{w'}+O(r^2)$。两份主要实指数之间只有二阶差。事实上
$$
           U(w)-16/w=\frac{(w-8)^2}{w(w-4)},\qquad
              \sqrt{9+L(P')^2}-\sqrt{w'}-\sqrt{U(w')}
                                   =O((w'-8)^2).
$$
这是在整枚复圆上的解析恒等与估计。对负 $Y$ 有
$$
       \frac1N S_Y(P',z_*-i t)
                = -2 t + O(t^2+r t+r^2+3-\mu_0)
                \qquad(0\le t\ll1).
 \tag{4}
$$
核对系数，在 $P_*$ 有 $\sqrt7\sinh\lambda_*=\sqrt2$，
$\sqrt7\cosh\lambda_*=3$。横相位随 $t$ 的导数为 $-3$，根指数的导数为 $-3\sqrt2/\sqrt{18}=-1$，故差为 $-2$。正 $Y$ 时两项同为衰减，$Y=0$ 无此指数。又在 $z_*-it$，
$$
       \nu=O(r),\quad |p|=O(t+r^2),\quad
                            |\operatorname{Im}p|\le C(r^2+rt).
 \tag{5}
$$
因纵向主项在实 $w'$ 时为实，减去 $L(P')$ 后在 $t=0$ 消失至二阶。横相位参数停在固定紧域。

在 $t=\delta$，$r^2=o(\delta)$。用[线性损失 (3)](time-cell.md)取其任意小损失低于 $\delta/10$，再取 $3-\mu_0\ll\delta$。若 $|z-z_0|\le h_0\delta$，上列实指数及虚 $p$ 估计只增加 $O(h_0\delta)$，故 (3) 给 (2) 中间一行，$h_0$ 可统一选。较大盘同理给最后一行。这里用的是[固定实纵向段的常数](time-cell.md)，不按精细时间错位的较小 $p$ 段选取线性损失。

## 确认与原角函数相同

在 $z=z_*-it$、$\delta\le t\le t_0$，取小的固定 $t_0$，由 (4)–(5) 及相同估计，盒和在这段路径的邻域绝对范数收敛。先在 $t=t_0$ 旁识别。取 $r$ 小且 $\mu_0$ 足够靠近三，在该处有[原角内带 (1)](vacuum-angle.md)的严格余量。那一延拓正是先按纵向实测试在横位置盒上求和，再延拓纵向。对每枚盒用 (3) 之前的取值法，求和与小复纵向取值可在共同内区交换，因为这里已有 (4) 的严格指数余量及 (3) 型逐盒纵向估计。若用光滑总谱测试先验证，可以在 $|P-P_*|_\infty<2r$ 上取，仍有同样的估计。故其和为[实角约化后的向量函数](cross-phase.md)在移动角度上的值。式 (1) 的移动角度也可按谱乘子逐项代入，在此严格内域有共同收敛。由条带中的唯一性，(2) 首行成立。没有假设原角级数能在 $z_*$ 本身求和。
