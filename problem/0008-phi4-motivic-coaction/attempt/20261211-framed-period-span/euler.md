# 最高 Hodge 线等价于恰好两个负指数

[指数界](indicial.md)的 $r$ 计入了对数重数。对每个圈数至少三的题面图，
\[
 \boxed{\quad
 I_G^{\mathfrak m}\in F^{d-2}\quad
 \Longleftrightarrow\quad r=2\quad
 \Longleftrightarrow\quad
 q(X)=(X+1/2)(X+1/4).
 \quad}
 \tag{1}
\]
因此 Martin 级数的负指数是否只有这两项，等价于[三价点的最高线条件](five.md)，也等价于[二次完全交的截断判据](pin.md)。这里计最小 Picard–Fuchs 方程的所有局部解中实际出现的负指数。较大湮灭方程可能引入额外根。

证明中给出对**所有**图的精确微分关系。先用两个自由坐标把极点归到三个指定森林形式上，再在纤维上施行 Euler 算子。此次仅用一般纤维上的上同调，无须将正链通过所有有理坐标搬移。

## 两个多项式坐标

取[三价点](star.md)的三条边，分别记变量为 $a,x,y$。余下射影变量记作 $\alpha$，在其中固定一个坐标为一，体积记为 $\Omega$。取
\[
 C_i=p_i/A,\qquad X=x+C_2,\quad Y=y+C_3,\quad U=X+Y,
 \quad M=AU,\quad B=A(XY+C_1U).
\]
则 $\Psi=Ma+B$。取三个有理坐标
\[
 t=\frac{B}{Ma+B},\qquad k=\frac XU,\qquad
 w=\frac{XY}{XY+C_1U}.
\]
其逆为
\[
 a=\frac{B(1-t)}{Mt},\qquad
 U=\frac{C_1 w}{k(1-k)(1-w)},\qquad X=kU,\quad Y=(1-k)U.
\]
以下忽略共同的方向号。直接求导得
\[
 \omega:=\frac{\nu}{\Phi}
    =dt\wedge dk\wedge d\log w\wedge\frac{\Omega}{A p_1}.
 \tag{2}
\]
确实 $da/(Ma+B)^2$ 给 $\pm dt/(MB)$，另有 $dx\wedge dy=U\,dk\wedge dU$，在楔 $dk$ 和基底体积后
$d\log w=C_1 dU/(U(C_1+k(1-k)U))$。

写 $\alpha^\Pi$ 为余下边变量的乘积。则
\[
 \Phi=\frac{MB}{t(1-t)\,xy\,\alpha^\Pi},\qquad
 \frac{MB}{xy}=
 \frac{A^2 C_1^3 w^2}
 {k(1-k)(1-w)
  (C_1 w-C_2(1-k)(1-w))(C_1 w-C_3 k(1-w))}.
 \tag{3}
\]
故在基底与 $w$ 固定时，$\Phi^{-1}$ 关于 $t,k$ 分别为二次、四次多项式的乘积再乘与二者无关的因子。关于 $t$ 的根为 $0,1$，关于 $k$ 的根为
\[
 0,\quad1,\quad
 1-\frac{C_1 w}{C_2(1-w)},\quad
 \frac{C_1 w}{C_3(1-w)} .
 \tag{4}
\]

## Euler 关系

令 $\theta=z\nabla_z$，对一般纤维 $\Phi=z$ 和总顶形式 $\xi$ 写
\[
 [\xi]_z=\left[\frac{\xi}{d\log\Phi}\Big|_{\Phi=z}\right].
\]
在一切所需形式正则的共同稠密开集上使用。若 $\xi$ 在某一坐标 $b$ 上为 $db$ 乘独立于 $b$ 且不含 $db$ 的其余坐标的顶形式，$E=b\partial_b$，则
\[
 d\iota_E\xi=\xi,\qquad (\iota_E\xi)|_{\Phi=z}
             =(E\log\Phi)\frac{\xi}{d\log\Phi}\Big|_{\Phi=z}.
\]
按 Gauss–Manin 连接定义，
\[
 (\theta+1/l)[\xi]_z
   =\theta\,[(1+(E\log\Phi)/l)\xi]_z .
 \tag{5}
\]
若 $\Phi^{-1}$ 对 $b$ 是 $l$ 次多项式，根为 $\rho_j$，则在相应外积中右侧把
\[
 db\ \longmapsto\ -\frac1l\sum_{j=1}^l \rho_j\,d\log(b-\rho_j).
 \tag{6}
\]
因为 $E\log\Phi=-\sum b/(b-\rho_j)$，$d\rho_j$ 的贡献在楔上其余坐标的顶形式时为零。

依次对 $t,k$ 用 (5)。第一次只引入 $-\frac12d\log(t-1)$，因此不影响第二次。记两次 (6) 后的总形式为 $\xi_2$，有
\[
 (\theta+1/2)(\theta+1/4)[\omega]_z=\theta^2[\xi_2]_z .
 \tag{7}
\]
由 (4)，每个根乘 $d\log w\wedge\Omega/(A p_1)$ 都是
\[
 d\log w\wedge\frac{\Omega}{A p_1},\quad
 d\log(1-w)\wedge\frac{\Omega}{A p_2},\quad
 d\log(1-w)\wedge\frac{\Omega}{A p_3}
\]
的有理线性组合。这里用了 $C_1/C_i=p_1/p_i$。所以若图有最高线，$\xi_2$ 在任一光滑射影解消上都是对数顶形式。三个森林形式都对数，另外三个微分都是有理函数的对数微分，取共同的正规交叉模型即可。此项检验涉及完整有理形式，不能仅靠对 $k$ 的一般直线看极点。

## 退化处与全部支路

左侧 $[\omega]_z=[\nu/d\Phi]$，正是[幂矩定理](power.md)的 $S(1)$ 中生成最高线的留数。将一般射影纤维限制到上述开集不损失这个纯商。事实上最高正则顶形式在稠密开集的上同调中不为零，见[最高形式](logarithmic.md)。而 $S$ 本身简单，故限制在整个 $S(1)$ 上单射。这里比较的是变分，缩基去掉必要的有限点。

对任一对数总顶形式 $\xi$，$[\xi]_z$ 在共同幺幂覆盖的 Deligne 格里无负幂。可以按[局部系数证明](coefficient.md)核验。取到零点小邻域的适当模型，去掉水平边界以得到一般开纤维，竖直支撑与水平边界同时正规交叉。计算开纤维上同调时沿水平边界用 $*$，故总对数复形没有水平的负扭转。取 $z=u^l$ 后 $\frac{du}u\wedge \xi/(d\log\Phi)=\xi/l$。乘 $u^j$，$j>0$，在每一竖直分支的对数格内均消失，故局部一次管中的该系数为零。为明确这一比较，沿水平开嵌入先取导出 $*$，再对竖直管取 $*$，相应对数复形为全部边界的对数复形；沿竖直支撑改用 $!$ 时乘竖直约化理想，逐坐标的幂零对数复形即验证这两项。适当基变换保证中央的管读取全部行，穿孔基局部一次项按 Leray 单射到总管。于是所有规范负次系数均为零。等价地可用半稳定族的相对对数 de Rham 格。$\theta$ 保持此正则格。

因此在有最高线的情形，(7) 中左侧也没有负幂。单射情形可在对偶行上读出，因任意局部水平行均可在一个扇形上延拓成大空间的水平行。由 $S$ 的全部行正是 Martin 解的张成，得 $q$ 整除 $(X+1/2)(X+1/4)$。反向，[指数下界](indicial.md)及[三价点界](star.md)给 $r\ge2$，而 $r\le2$ 迫使振幅在 $F^{d-2}$。于是得到 (1)。这里不依赖[四因子判据](quarter.md)的独立计算。

对未解决的图，(7) 仍有效。所需新负指数全来自三个基底顶形式带额外对数微分后的类。若一张 $j$ 圈图能补足八圈 K3 伴随方向，则这三个项之和在 (7) 右侧必须还含总重数至少 $2j-14$ 的负指数，按所有局部行读数。证明只是 $r\ge 2j-12$ 和二次算子最多消去两重。仍未给该残余重数以全圈上界。
