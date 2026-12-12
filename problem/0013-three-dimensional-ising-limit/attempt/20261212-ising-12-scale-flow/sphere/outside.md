# 所有实外盘的比较与取等尺度

Lacia，ising-12。固定三维单位键最近邻、精确临界、零场、无限体积自由态的任意一枚实际磁切线 $X$，在同一增广网取极限。采用[双变量角窗 (2)](../limit.md#双变量角窗)、[两因子 (1)–(5)](../strip.md)、[复磁波强插值 (2)–(6)](../lift.md)、[公共倍数 (1)–(7)](../cone/multiple.md)、06 [盘外精确交 (1)](../../20261211-c4-06-exterior-response/disk/intersection.md)和[条带 Hardy 交 (3)–(5)](../../20261211-c4-06-exterior-response/disk/hardy.md)及各自候选前提。这里的外盘允许所有实平移、推进和转向。结论给同一有限表的实域比较，不能把夹角的两次极限交换。

## 外盘参数

在 $u_x=t_{\rm phys}-x,v_x=t_{\rm phys}+x,y$ 的顺序，原盘 $D_R$ 两顶点为 $(-2R,0,0)$ 和 $(0,2R,0)$。任意包含 $D_R$ 的双锥 $D'_R$，两顶点唯一写作
$$
     (-2\alpha R,-a/R,y_+),\qquad (b/R,2\beta R,y_-)
$$
且
$$
     \alpha,\beta\ge1,\quad a,b\ge0,\quad
     y_+^2\le 2(\alpha-1)a,\qquad y_-^2\le 2(\beta-1)b .
$$
确实只须过去顶点往因果过去平移，未来顶点往因果未来平移。取原盘参数 $p=1-t/R^2$，$\Re t>0$，$|q|<1$ 固定。在同一复点上，$D'_R$ 的四分之一次幂向量按[嵌套收缩 (1)](../strip.md#嵌套条带)作用于 $b_R(p,q)$ 定义，故内点实窗和双参数延拓一致。记其范数平方为 $N'_R$。令
$$
       \eta=\Psi(U=i(1-q),V=it,x=0),\quad U=t_{\rm phys}-y,\quad
       V=t_{\rm phys}+y,\quad Q_y=u(Y^2+\kappa)
$$
如[夹角稿 (1)](corner.md#单个参数先靠边)。$u$ 是 $V$ 的动量，$Y$ 是横向 $x$ 的谱位置。

若上述六个外盘参数趋于有限数，以相同字母记极限。则
$$
 \boxed{\quad N'_R\longrightarrow
   \left\| e^{u\left[\frac{(Y+y_+)^2+\kappa}{4\alpha}
                +\frac{(Y-y_-)^2+\kappa}{4\beta}-(a+b)/2\right]}
                                    \eta\right\|^2 .\quad}         \tag{1}
$$
同时成立于任意有限表的 Gram 核。对不要求六参有界的任意外盘序列，还有单点充要条件
$$
 \boxed{\quad
     N_R(p,q)-N'_R\to0\quad\Longleftrightarrow\quad
                  (\alpha-1)+(\beta-1)+a+b\to0 .
       \quad}                                                       \tag{2}
$$
这些比较没有要求内部长度非零。

## 适配实楔和两顶点

先令六个参数有界且收敛。取实坐标变换
$$
 \begin{gathered}
    X=x\cos\phi+y\sin\phi,\qquad Y_1=-x\sin\phi+y\cos\phi,\\
    T=Ct_{\rm phys}+S Y_1,\qquad Y_2=S t_{\rm phys}+C Y_1,\qquad
       C=\sqrt{1+S^2},\quad \phi=\mu_R/R,\quad S=\sigma_R/R,
 \end{gathered}
$$
使两顶点均落在 $Y_2=0$，且
$$
       \mu_R\to\tfrac12(y_+/\alpha+y_-/\beta),\qquad
       \sigma_R\to\sigma=\tfrac12(y_+/\alpha-y_-/\beta).
$$
事实上两端的 $Y_2$ 方程在紧集上连同一阶导数趋向
$y_+-\alpha(\mu+\sigma)=0$、$y_--\beta(\mu-\sigma)=0$，极限矩阵可逆。记过去顶点的 $T+X$ 为 $v_0$，未来顶点的 $T-X$ 为 $u_0$，则
$$
    -R v_0\to a_0=a-y_+^2/(2\alpha),\qquad
     R u_0\to b_0=b-y_-^2/(2\beta),\qquad h=(a_0+b_0)/2.
$$
例如过去顶点的 $R(T+X)$ 为
$-a-\alpha(\mu_R+\sigma_R)^2/2+(\mu_R+\sigma_R)y_++o(1)$。
故在 $T_0=(v_0+u_0)/2,X_0=(v_0-u_0)/2$ 切楔处，两侧纵光跨度分别为 $2\alpha R+o(R),2\beta R+o(R)$。用此处适配盘的两个截锥，曲率即这两份跨度的倒数。它们经沿 $Y_2$ 的倍率 $R$ 推进后，条带左因子的方向均趋于正 $y$，系数趋于
$$
                  d_+=1/(4\alpha),\qquad d_-=1/(4\beta).
$$
此处外盘在所选楔标架可非等曲率，06 的盘交按纵向实推进与平移搬运即可。

对实际复点写 $A=1-q$。其原坐标满足
$x-i y=t/R$，$x+i y=RA$。先换到新楔的四分之一次幂，即取 $(i(X-X_0),i(T-T_0),Y_2)$，再作上述推进。整个双圆盘上合法，由[实外楔 (1)](tangent.md#普通实楔)的前管性与全纯唯一性。所得 $U,V$ 和横向点趋于
$$
       U=i A,\qquad V=i(t+h-\sigma^2 A/4),\qquad x'=\sigma A/2 .
$$
确实 $iX+Y_1=i e^{i\phi}(x-i y)$，而 $R(C-1)Y_1\to-i\sigma^2 A/4$。横向 Gaussian 如[偏转稿 (3)](tangent.md#两个实切面各自偏转)，所以极限磁波为
$$
                   \eta'= e^{-u h+u\sigma Y}\eta .                 \tag{3}
$$

## 交的极限

用 $Z=\left(\begin{smallmatrix}U&x'\\x'&V\end{smallmatrix}\right)$，$D=d_++d_-$。有
$$
   -Z^{-1}=\begin{pmatrix}
       i/A-i\sigma^2/[4(t+h)]&-\sigma/[2(t+h)]\\
       -\sigma/[2(t+h)]&i/(t+h)
    \end{pmatrix},
        \qquad \Im(-Z^{-1})-D E_{11}>0 .                           \tag{4}
$$
最后一项按 Schur 补为 $\Re(1/A)-D>\sigma^2/[4\Re(t+h)]$。确实 $\Re(1/A)>1/2$，而
$$
       \sigma^2\le 4(1/2-D)h
$$
由 Cauchy 得到。具体地用
$h\ge y_+^2/[4\alpha(\alpha-1)]+y_-^2/[4\beta(\beta-1)]$，
系数为一时对应分子为零，略去该项。

现可用[公共倍数](../cone/multiple.md#复方向曲线)与[强插值](../lift.md#不用最小奇异值)。为明确不等权情形，在上半面把前一稿的 $H(w)$ 换成
$d_+ w-d_-/w+i$，其余取基准权 $d=1$。仍有 $|H|\ge1$，
$|H|\le C\max(|w|,1/|w|)$，且 $\Im H$ 分别上盖 $d_+\Im w,d_-\Im(-1/w)$。因紧定位测试给 $d_*>1$，故实际趋近两正权的系数仍适用原估计。该稿 (7) 的稠密性不变，交投影强趋于 $\exp[i(d_+ w-d_-/w)Q_y]$ 的像投影。后一稿 (3) 的 $iC_R$ 换成 $-Z_R^{-1}-iD_{+,R}-iD_{-,R}$，其中 $Z_R$ 是推进后楔磁点的矩阵，$D_{j,R}$ 用对应曲率和方向。由 (4) 其虚部有共同正余量。因而原边界共同支配、交中强插值和最小范数公式给 $N'_R\to\|e^{D Q_y}\eta'\|^2$。这与 (3) 一起给 (1)。

以上先取外正则盘与开盘相同的半径。例外时在该外盘自己的静止系略缩和略放，选非例外半径。对于给定 $R$，原双圆盘上指定的有限复点可从一个**严格更小的同心原盘**延拓，因两模长都小于一。取小盘缩量趋零快到所有六参和复角参数的变化为 $o(1)$，并使 $R^2(1-p)$ 变化也是 $o(1)$。略缩和略放的外盘只须仍包含该严格小盘。由嵌套收缩的结合性，每个实际原复点向量映到所比较的盘均一致。两侧夹逼去掉例外半径。

## 取等的限制

将 (1) 指数从原指数 $u(Y^2+\kappa)/2$ 减去，第一侧的差除以 $u$ 为
$$
   \frac{\alpha-1}{4\alpha}
       \left[\left(Y-\frac{y_+}{\alpha-1}\right)^2+\kappa\right]
                     +\frac a2-\frac{y_+^2}{4(\alpha-1)} .
$$
$\alpha=1$ 时直接取 $a/2$。第二侧把 $(\alpha,a,y_+)$ 换成 $(\beta,b,-y_-)$。因果约束恰使两份都非负。所以整份外盘比较只是在同一真实角窗向量上乘一个正收缩。只要有一项参数非平凡，差严格正于几乎处处横坐标 $Y$。原角窗向量非零，故单点范数严格下降。

最后，若 (2) 右侧不成立，抽子列使至少一个顶点的 $\max(\alpha-1,a)$ 或 $\max(\beta-1,b)$ 统一大于一个正常数。沿该顶点的因果移线只走到这个固定最大值，另一顶点不动。所得中间外盘参数有界，子列收敛后非平凡。中间外盘已严格损失，原外盘的范数至多如此，证必要性。充分性由 (1) 直接得出。尚不能由此控制两个不嵌套区域读数的相对方向。
