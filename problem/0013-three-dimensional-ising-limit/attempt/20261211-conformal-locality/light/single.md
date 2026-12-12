# 单条切线的线段公式与磁质量导数

使用[真面移动截锥 (1)](plane.md)和[磁质量支撑 (1)–(3)](scalar.md)的候选前提，任取一条实际切线 $X$。不取轨道平均。$d\rho_X(M)$ 的规范为 $K_X(r)=(2\pi/r)\int e^{-rM}d\rho_X(M)$，$J$ 为单磁场内部等距嵌入，$\Lambda$ 为真实内部长度。对偶 Schwartz 函数定义 Hermitian 型
$$
        \mathfrak d_X(f,g)=\int\overline{f'(M)}g'(M)d\rho_X(M)
                           -\langle\Lambda Jf,\Lambda Jg\rangle .
$$
取 $f_z(M)=e^{-zM^2}$，$\Re z>0$，令 $D_X(a,b)=\mathfrak d_X(f_{\bar a},f_b)$。不预设 $\mathfrak d_X$ 在真实磁质量上有符号。对正实 $a,b$，$D_X$ 实对称，因实磁波和 $\Lambda$ 尊重楔反酉。

## 结论

令 $r>0,\ 0<w<1$，在 06 的[线段缺陷 (1)–(2)](../../20261211-c4-06-exterior-response/filter/segment.md)中用 $\ell=rw$。则有
$$
 \boxed{\begin{aligned}
     P_X(r,w)&=2\sqrt\pi\int_0^\infty
            l^{1/2}e^{-r^2 l}\,
             D_X\left(\frac{w}{4l},\frac{1-w}{4l}\right)\,dl,\\
       r\Lambda_{X,a}(r,rw)&=-\partial_w^2 P_X(r,w).
 \end{aligned}}                                                     \tag{1}
$$
这里 $\Lambda_{X,a}$ 是线段分布，$a$ 是迹的接触参数，与长度算子 $\Lambda$ 不同。特别地，内段在每枚切线上都有实解析密度。$P_X$ 对 $w\mapsto1-w$ 对称，两端连续取零。下列三项等价。

1. $\Lambda_{X,a}$ 在全部开线段上消失。
2. $P_X$ 恒为零。
3. $\mathfrak d_X=0$ 于全部偶 Schwartz 函数。

首项只需密度在某个非空开集上消失。三项均未被无条件证明。若首项对每条实际切线成立，则按[后续归约](selection.md)得到完整 Comparator C。

## 参考二次型

先在 [02 的旧坐标](../../20261211-ising-c4-02-entropy/scalar.md) $u=t_{\rm phys}-x,\ v=t_{\rm phys}+x$ 计算，$4ab=M^2+k^2$。物理坐标中的模差是此处的 $\sqrt2$ 倍。参考二次型在单磁波上取
$$
       q_{\rm der}(F,G)=\int db\,dk\,d\rho_X(M)
           \big(\overline{\partial_k F}\partial_k G+
                    \overline{\partial_M F}\partial_M G\big).
$$
式中 $b$ 来自 $Q=b(Y^2+h)$，已抵消外测度 $db/b$ 的分母。只对光滑测试使用，不需要它在任意质量测度上可闭。参考型减真实型正好是在 $b,k$ 上积分 $\mathfrak d_X$。

切口 $x=c$，右、左磁点如[磁权稿](magnet.md)。写 $s=x_1-c,\ t=c-x_2,\ L=s+t,\ y=y_1-y_2,\ r^2=L^2+y^2,\ w=t/L$。两点加共同正虚时间 $\epsilon$，右端真实时间为 $t_1$，左端为 $t_2$，取紧区间使 $|t_1|<s,\ |t_2|<t$ 且留余量。取
$$
      z_1=\epsilon+i(s-t_1),\quad z_2=\epsilon+i(t+t_2),
      \qquad Z=z_1+z_2,\quad W=2\epsilon-i(L+t_1-t_2).
$$
真空波配对的公共相位为 $\exp(-Wb-iky-Z(M^2+k^2)/(4b))$，不含 $c$。对 $q_{\rm der}$，两侧微分的振幅各关于 $c$ 为一次。对 $c$ 作二阶导数后，积分的额外乘数为 $(M^2+k^2)/(2b^2)$，换回 $db\,dk\,d\rho_X/b$ 即 $2a$。因而在零实时间、去掉阻尼后，
$$
             \frac{\partial_c^2 B_{\rm der}^{\rm old}}{i}
                      =\partial_{x_1}K_X(r) .                        \tag{2}
$$
这里对 $x_1$ 的导数按点核理解，即 $K_X'(r)L/r$。核的时间导数在等时为零，且 $\partial_{x_1}=-\partial_{u_1}+\partial_{v_1}$，故 $\partial_{x_1}=-2\partial_{u_1}$ 作用在该核上。这也核对了 $2a$ 的号。阻尼消除可先在独立时空测试上按[磁质量稿末段](scalar.md)作，再由二点在类空区域的光滑性回到锐时。

## 转动积分路径

在内积第一槽放左磁点，参考减真实的配对为
$$
 \begin{split}
     \mathcal E^{\rm old}_\epsilon
      &=\int_0^\infty db\int_{\mathbb R}dk\
       e^{-Wb-iky-Zk^2/(4b)}
                  D_X(z_2/(4b),z_1/(4b))\\
      &=\frac{2\sqrt\pi}{\sqrt Z}\int_0^\infty b^{1/2}
                e^{-(W+y^2/Z)b}D_X(z_2/(4b),z_1/(4b))\,db .
 \end{split}                                                        \tag{3}
$$
对固定 $\epsilon>0$，$z_i$ 在第一象限，$W+y^2/Z$ 在第四象限。故 $b$ 可以转到正虚轴。在闭四分之一圆内两个 $z_i/b$ 的辐角留在 $(-\pi/2,\pi/2)$ 中一个紧段，$D_X$ 由[磁质量稿 (3)](scalar.md)给多项式上盖。在无穷处用指数，在零点处 $b^{1/2}$ 乘该上盖为 $O(|b|^{-1/2+\delta_-})$。两端小圆与大圆的贡献趋零。转到 $b=iB$ 后，$B>0$，在固定紧几何内去掉 $\epsilon$ 时两扇区及无穷端指数衰减均一致，允许固定阶参数微分。取两真实时间为零，
$$
       \lim_{\epsilon\downarrow0}\mathcal E^{\rm old}_\epsilon
          =\frac{2i\sqrt\pi}{\sqrt L}\int_0^\infty
                   B^{1/2}e^{-r^2 B/L}
                     D_X(t/(4B),s/(4B))\,dB
          =iL P_X(r,w).
$$
这些式子在留余量的真实参数处都有复邻域延拓。故取真实时间磨光再去掉时，与先按阻尼在配对式中给出的结果相同。处理未截断模差的型收敛用[磁质量稿末段](scalar.md)及[平面换算末节](plane.md)的相对时间换序。

由 (2) 扣掉最后一式的 $c$ 二阶导，再换到 $2du\,dv-dy^2$ 单位，
$$
             \frac{\partial_c^2 B(c;0,0)}{i\sqrt2}
                    =\partial_{x_1}K_X(r)
                              -\frac1L\partial_w^2 P_X(r,w).
$$
与[平面换算 (1)](plane.md)比较，$\ell$ 沿左端到右端量起，$dc=L\,dw$，$d\ell=r\,dw$。按[真面线段 (1)](../shellflux/segment.md)即得 (1)。空间的乘积测试和切口测试已能覆盖每个内部构形。

## 可逆性

在任意正 $r$ 紧段，式 (1) 的积分上盖在 $\Re w,\Re(1-w)>0$ 的每个紧段上局部一致。实端点由 (3) 所用的质量上盖，得
$$
           |P_X(r,w)|\le C_r [w(1-w)]^{(1-\delta_+)/2}.
$$
故 $\Lambda_{X,a}=0$ 使 $P_X$ 关于 $w$ 为仿射，进而恒零。对每个固定的 $w$ 由一次 Laplace 唯一性，得到 $D_X(w/(4l),(1-w)/(4l))=0$ 对所有 $l>0$。这里连续性消除几乎处处的限制。实正两变量由此取遍。固定正参数求任意次导数，得 $\mathfrak d_X$ 在 $M^{2n}e^{-M^2/2}$ 的张成上为零。偶 Hermite 展开在偶 Schwartz 拓扑稠密，两项都在此拓扑连续，故 $\mathfrak d_X=0$。反向直接由 (1)。本页仅在单枚切线上作这些等价。

**交叉核验**　在磁权概率下对 (1) 左侧做平均时，右侧的 $P_X$ 精确成为 $r^{-2d}P(w)$。可由 (3) 与[磁权稿 (4)–(5)](magnet.md)比较，或先由内段等式得二者之差为仿射，再用共同端点界。这里并未将单切线的 $D_X$ 当成 02 的非负频率函数 $D(\xi)$。
