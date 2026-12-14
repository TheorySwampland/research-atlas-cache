# 两侧窄条上的法导数可以只用有界质量

## 1　非等向估计

采用[近光锥稿 (3)–(4)](nearshell.md)的候选前提和记号。$x_1$ 是面内横向，$x_2$ 是面内纵向。给定 $L,d>0$ 及横向紧区间 $I$，取 $0<h\le1$，任意开集及面窗满足
$$
 D_h\subset\{x:\operatorname{dist}(x_1,I)>d,\ |x_2|<Lh\},\qquad
 \operatorname{supp} f_h\subset I\times[-Lh,Lh].
$$
不限定左右各侧区间的数目和总长度。用 $a=|p_1|,\ q=|p_2|$，有
$$
 \boxed{\quad
 \|w_{D_h}(f_h)\|_2^2\le C
   \int |\widehat f_h(p)|^2
           (a^2+aq+h^{1/2}q^{3/2}+h^2)\,d^2p .
 \quad}                                                            \tag{1}
$$
特别对固定实或复光滑紧窗 $f$ 取 $f_h(x)=f(x_1,x_2/h)$，**不乘归一化因子**，则有
$$
                         \|w_{D_h}(f_h)\|_2\lesssim_f 1 .          \tag{2}
$$
在此几何中，按[真面外导数 (2)][border]的整面修正项只能直接得到 $O(h^{-1/2})$，按[近光锥估计 (1)](nearshell.md)为 $O(h^{-1/4})$。更重要的是，这次的真空波在送给外片之前，质量 $M$ 已经一致紧。后文 (6) 说明其准确含义。所有结论仍是纸面候选。

## 2　只在纵向传播

取 $T=c/h$，$0<c<d^2/(8L)$。固定光滑偶函数 $\zeta$ 支于 $(-1,1)$，在零附近等于一。令
$$
  L_T(E,q)=\int_0^\infty\zeta(t/T)\sin(tE)\cos(tq)\,dt,\qquad
  B_T(E,p)=\frac{E}{M^2}-L_T(E,q).
$$
这里 $E=\sqrt{M^2+a^2+q^2}$。有
$$
              w_{D_h}(f_h)=-P_{D_h}B_T U_0(f_h).                  \tag{3}
$$
$U_0$ 的形式意义同[近光锥稿](nearshell.md)，右边在乘完 $B_T$ 后先于整面取强极限。不同之处在于 $\cos(tq)$ 仅为纵向两次平移的平均。对两平移后的任一支撑点 $y$ 和任一 $z\in D_h$，当 $0\le t\le T$ 时
$$
        |y-z|^2-t^2\ge d^2-4Lht>d^2/2 .
$$
因此在每个固定 $h$ 下，可对这些平移的全部时空支撑使用近光锥稿第 2 节的类空实性。严格说先把纵向和横向的原窗固定，令应力的 Euclidean 磨光高度趋零。相关时空位置在紧集里，允许依赖 $h$ 的复延拓半径，由有限覆盖可将实性用在正弦积分上。得到 $P_{D_h} L_T U_s(f_h)\to0$ 于 $s\downarrow0$。余项强收敛由下节给出。这里不要求随 $h$ 一致的实时间迹导数估计。

## 3　剩余的横动量项及质量上盖

写 $R(v)=-\int_0^\infty\zeta'(t)\cos(tv)\,dt$。三角恒等式给出
$$
 M^2 B_T
    =\frac{E a^2}{M^2+a^2}
      +\frac{M^2}{2}
              \sum_{\pm}\frac{R(T(E\pm q))}{E\pm q}.               \tag{4}
$$
第一项是仅用纵向传播的代价，第二项来自时间截止。因 $E-q=(M^2+a^2)/(E+q)$，$M^2/(E-q)\le2E$，有
$$
 |M^2 B_T|\lesssim_l E
     \left(\frac{a^2}{M^2+a^2}+(1+T(E-q))^{-l}\right).
$$
对于第一项，$E\le M+a+q$。由 $\rho_0([0,m])\le C m$，从 $M=a$ 向外作二幂分段可得
$$
       \int E\frac{a^4}{(M^2+a^2)^2}\,d\rho_0(M)
                                  \lesssim a^2+a q .
$$
$a=0$ 时直接为零。对于第二项，在 $\sqrt{M^2+a^2}\le q$ 时 $E\asymp q$，$E-q\gtrsim M^2/q$，故
$$
    \int_{\sqrt{M^2+a^2}\le q} E(1+T(E-q))^{-2l}\,d\rho_0
                         \lesssim q\sqrt{q/T}\qquad(l\ge2).
$$
余区 $E-q\gtrsim E$，将上式被积函数先压到 $C T^{-1}(1+TM)^{1-2l}$，积分至多 $C T^{-2}$。合并得
$$
          \int |B_T|^2\frac{M^4\,d\rho_0}{2E}
                \lesssim a^2+a q+q^{3/2}T^{-1/2}+T^{-2}.          \tag{5}
$$
按近光锥稿 (3)，这就给出 (3) 的强极限、(1) 和 (2)。最后一步换元 $s=h p_2$，有 $\widehat f_h(p)=h\widehat f(p_1,s)$，因而右边被
$C\int |\widehat f(p_1,s)|^2(1+a^2+a|s|+|s|^{3/2})\,dp_1\,ds$
控制。

对同一固定形状 $f$，设 $\Pi_{h,B}$ 为联合谱窗
$$
          |p_1|\le B,\qquad B^{-1}\le h|p_2|\le B,\qquad M\le B
                    \qquad (B>1).
$$
则
$$
    \boxed{\qquad
         \lim_{B\to\infty}\sup_{0<h\le1}
             \|(1-\Pi_{h,B})B_T U_0(f_h)\|_2=0 .
           \qquad}                                                 \tag{6}
$$
确实两个动量窗外先由前述可积上盖控制。在固定的有界 $a,|s|$ 区，$h E\le C(1+M)$，$T(E-q)=c(M^2+a^2)/(h(E+q))\gtrsim M$ 于 $M\ge1$。故在 (5) 左边乘上换元后的 $h$，$M\ge1$ 时相对 $d\rho_0$ 的密度至多 $C M^{-3}$，尾部一致小。所有常数都可用同一条谱累计上盖。

## 4　用两列磁窗测试

若开线段内的缺陷不为零，按[两磁窗 (1)][seg]及[窄条 (2)][strip]可取固定横向互离的三枚实光滑窗 $f,g_-,g_+$，使上述 $D_h$ 含 $g_{\pm,h}$ 的支撑，且
$$
 G_h=h^{-2}\xi(g_{-,h})\xi(g_{+,h}),\qquad
       \lim_{h\downarrow0} E[w_{D_h}(f_h)G_h]\ne0 .                \tag{7}
$$
说明缩窗几何。在线段分布内选取两端横坐标 $y_1<z_1$ 及中间横坐标 $x_1$。在[两磁窗 (1)][seg]中令两个纵坐标分别为 $h v,h w$，两面积因子正好消去 $h^{-2}$。令内段参数为 $\theta=\ell/r$，其中 $r=\sqrt{(z_1-y_1)^2+h^2(w-v)^2}$。三个纵向窗依次取 $v,w,(1-\theta)v+\theta w$，取前两个为固定小支撑的光滑概率窗，第三个在其凸包上恒一。固定 $y_1,v,w$，将 $z_1$ 换元为 $r$，Jacobian 在所取正距内光滑并趋于一。所得测试在 $(r,\ell)$ 的紧内段上以任意固定阶导数收敛，横向部分的极限就是
$$
           \int g_-^1(y_1)\,g_+^1(y_1+r)\,f^1(y_1+\ell)\,dy_1 ,
$$
上标表示横向因子。取左窗为零点附近近似单位，另两窗分别在所需 $r,\ell$ 附近取乘积测试，便有非零配对。这里 $h\to0$ 前三枚横向因子已固定，系数按两磁窗原稿的常数。

由磁二点上盖和固定距密度比较，$\|G_h\|_2\lesssim h^{1-2\beta}$。确实每个归一条窗的方差被
$C\int_{|x|<C,|v|<C}(x^2+h^2v^2)^{-\beta}\,dx\,dv\lesssim h^{1-2\beta}$
控制。因此 (2) 所给上界与 (7) 所需下界之间只差 $2\beta-1$ 阶，得到 $o(h^{2\beta-1})$ 就足以排除这份非零缺陷。具体卡点在于 (6) 只控制普通二次范数，不能乘一个可能发散的 $\|G_h\|_2$ 后直接把 $B$ 固定。这里也没有从单独紧性推出任何幂衰减。

[border]: ../../20261211-conformal-locality/shellflux/boundary.md
[seg]: ../../20261211-conformal-locality/shellflux/segment.md
[strip]: ../../20261211-conformal-locality/shellflux/strip.md

## 5　可以在固定质量窗内保持严格信号

解决第 4 节末尾的一项困难。采用[同纵坐标磁对 (1)–(2)][pair]的候选输入。将两站的纵坐标强制相同，改读
$$
   Z_h=\int h^{-1}g(v/h)\,\eta(y,z)
         \big[\xi(y,v)\xi(z,v)-K_X(|z-y|)\big]\,dv\,dy\,dz ,
$$
其中 $K_X$ 是磁二点，$\eta$ 是左右两横向窗的乘积，$g$ 是纵向光滑紧支概率窗。该稿在 $2\beta-1<1/2$ 下给出其二次定义。取 $\operatorname{supp}g\subset(-L,L)$，上述 $D_h$ 取为左右窗支撑的相应开矩形邻域，$Z_h$ 在其中可读。令 $K_*^2=M^2+p_1^2$，使用稍窄的谱窗
$$
 \mathcal P_{h,B}=\mathbf1_{\{K_*\le B,\ B^{-1}\le h|p_2|\le B\}},
                    \qquad B\ge2 .
$$
写 $W_h=B_T U_0(f_h)$。若开线段缺陷不为零，则有固定的形状 $f,g,\eta$，固定有限 $B$ 及 $c_*>0$，使所有 $0<h\le1$ 同时满足
$$
 \boxed{\quad
 |\langle\mathcal P_{h,B} Z_h,\mathcal P_{h,B} W_h\rangle|
       \ge c_*,
 \qquad \|\mathcal P_{h,B} Z_h\|_2+
         \|\mathcal P_{h,B} W_h\|_2\le C_B .
 \quad}                                                           \tag{8}
$$
这里在谱窗前配对的读数严格独立于 $h$，而谱截断的配对误差为 $O(B^{-1})$，一致于 $h$。故即使 $Z_h$ 的普通二次范数可能增长，检出缺陷也只需**一个固定有界质量窗里的两列有界向量**。

### 公共纵坐标

按[同纵坐标 (1)][pair]，在固定 $h$ 下先用两个纵坐标各自磨光。取极限时，左边与 $w_{D_h}$ 的配对用二次收敛，右边的[两磁窗 (1)][seg]使用第 4 节的换元，测试在内段任意阶导数收敛。也可先作纵坐标的有限 Riemann 和。两个纵坐标同为 $v$ 时，$r=z-y$，中点窗也在纵坐标 $v$ 读取。若 $f(x_1,x_2)=f^1(x_1)f^2(x_2)$，$f^2$ 在 $g$ 的支撑上恒一，则精确有
$$
   -2\langle Z_h,W_h\rangle
     =2 E[ Z_h w_{D_h}(f_h)]
     =\left\langle\Lambda_a(r,\ell),
                 \int\eta(y,y+r) f^1(y+\ell)\,dy\right\rangle .   \tag{9}
$$
第一式由 (3)，取实窗。按第 4 节选择横窗使此常数非零。

### 保留质量权再作纵动量积分

在[同纵坐标 (2)][pair]的纵向推进直积分中，$Z_h$ 的波是
$\widehat g(hp_2)\zeta_\eta$，$p_2$ 的积分权为 $dp_2/(4\pi E)$，其中 $E=(p_2^2+K_*^2)^{1/2}$。记除去纵向变量后的 Hilbert 空间为 $\mathcal H_*$。取
$$
       2\beta-1<s<1/2,\qquad
       \|(1+K_*^2)^{-s/2}\zeta_\eta\|_{\mathcal H_*}<\infty .
$$
在此分解中，把 $W_h$ 的波记作 $W_h[p_2]$，与 $Z_h$ 配对后令 $\sigma=h p_2$。将 $1/E$ 全放到 $W_h$ 一侧，由 (3) 所用的[真空迹谱 (3)](nearshell.md)，对每个只依赖 $M,p_1$ 的谱集 $F$ 有
$$
 \begin{aligned}
 &\left\|(1+K_*^2)^{s/2}\mathbf1_F\,
           \frac{W_h[\sigma/h]}{h E}\right\|_{\mathcal H_*}^2\\
 &\quad\lesssim
       \int_F |\widehat f(p_1,\sigma)|^2(1+K_*^2)^s
             \left|\frac{M^2 B_T}{E}\right|^2 dp_1\,d\rho_0(M).
 \end{aligned}                                                      \tag{10}
$$
这只用真空迹的联合谱范数，常数吸收 Fourier 规范。确实在推进分解的原始变量 $b$ 上，$db/b$ 对每个 $K_*$ 化成 $|dp_2|/E$，普通空间窗因子是 $h\widehat f(p_1,\sigma)$。可先加有界动量质量截断验证，再在 (10) 的界下取极限。

由 (4) 有
$$
 \left|\frac{M^2 B_T}{E}\right|
       \le C \frac{1+p_1^2+|\sigma|^2}{1+K_*^2}.
$$
事实上 $T(E-q)=c K_*^2/(hE+|\sigma|)$，$hE\le K_*+|\sigma|$，故时间尾项也满足此界。于是 (10) 的左端开方后，对 $F$ 取全集至多为 $C_j(1+|\sigma|)^{-j}$，对 $F=\{K_*>B\}$ 还可再乘 $C B^{s-3/2}$。后式用每个 $K_*\asymp A$ 档的质量累计至多 $C A$，$p_1$ 积分用 $\widehat f$ 快降支付。

将 (10) 与 $\widehat g(\sigma)\zeta_\eta$ 用正负 $s$ 阶配对，再积 $d\sigma$，可知删去 $K_*>B$ 的误差至多 $C B^{s-3/2}$，删去 $|\sigma|<B^{-1}$ 或 $|\sigma|>B$ 的误差至多 $C/B$。这就是声称的一致截断误差。$\|\mathcal P_{h,B}W_h\|$ 已由 (5) 控制，另一端由 $E\ge |p_2|$ 得
$$
      \|\mathcal P_{h,B} Z_h\|^2\lesssim B^{2s}\log B .
$$
固定足够大的 $B$，由 (9) 即得 (8)。

应注意 (8) 是普通谱投影后的内积。作了投影，$Z_h$ 未必仍可在原来两个面片读出，故没有从它推出 $\|P_{D_h}W_h\|$ 的常数下盖。若能证明对这些固定 $B$ 的有界质量波，纵动量趋于无穷时两者趋于正交，就消去了该场的开段缺陷。尚未由局域性得到此正交。

[pair]: ../../20261211-conformal-locality/shellflux/pair.md
