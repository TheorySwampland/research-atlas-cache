# 体唯一性只需去热商的三次上界

## 1　原格结论

固定题定模型。用[两壳第 1 节](triangle.md)的完整分隔格壳，内外半径 $N,LN$，各自以无限体积自由态边际的二次范数计。$T_{N,L}$ 是内读数给定外壳的条件期望。限制在去常数、翻号偶、立方不变扇区。以
$$
          E=\tfrac16\,\sigma_0\sum_{|v|=1}\sigma_v
                      -\left\langle\tfrac16\,\sigma_0\sum_{|v|=1}\sigma_v\right\rangle
$$
给定各壳的预测为热方向，$Q_N$ 正交去掉这一条线。记
$m_{N,L}=\|Q_{LN} T_{N,L}Q_N\|$。

**定理（纸面候选）。** 沿用[热混合第 1–3 节](drift.md)、[曲面制备 (4)](bentpatch.md)、[反射残差第 2–3 节](masscontrast.md)、[热曲率律 (1)](ijet.md)及其上游的候选前提，含从非唯一到存在非固定切线的[固定端选择](selection.md)。则
$$
 \boxed{\qquad
       \limsup_{N\to\infty}\max_{L=2,3}L^3 m_{N,L}\le1
                                    \quad\Longrightarrow\quad {\rm C}.
       \qquad}                                                     \tag{1}
$$
左边是**尚未证明**的一份原格不等式。允许恰好等于一，允许去热前有任意热泄漏，允许边缘标量有重数。与[定比热检验](heatratio.md)、[局部指数稿 (1)][slope]相比，已整个删去第二项。也不需要另证迹的幂包络、剪切的反向保持或热二点有正则变化。这里先证明使用绝对单位的版本。

## 2　球面热零读数

设 (1) 左边成立，C 失败。引用[热混合第 2–3 节](drift.md)分母用 $L^{-3}$ 的版本。得非空全伸缩不变紧集 $M$，与固定集不交。简述两倍率各自用在哪里。中心应力迹 $\Theta$ 在球面预测中正交扣去热标 $\epsilon$ 后的平方范数为 $D(r)$。$r^6D(r)$ 在两种步长上同为非增，取负时间平均的支撑得共同等号，两步不可公度，故沿每条轨道
$$
                      D(r)=C_0 r^{-6},\qquad C_0>0 .
$$
等号又使反向预测相容，给平移旋转不变荷 $\ell$。以下沿一条轨道保持物理单位不变。写 $b,f,K$ 分别为 $\Theta\Theta,\Theta\epsilon,\epsilon\epsilon$ 的分离二点，$c=f/K$。取热标使磁对首项为正。必要时把整个应力及其对偶荷同乘 $-1$ 使 $f>0$。由[热混合 (3)–(5)](drift.md)与[曲面制备 (4)](bentpatch.md)，在每个半径 $R$ 上
$$
 \begin{aligned}
       G_R(A)&=\langle (\Theta(0)-c(R)\epsilon(0))A\rangle
                                  -D(R)\ell(A)=0 ,\\
       V(R)&=b(R)-c(R)f(R)=D(R),\qquad c'(R)<0 .
 \end{aligned}                                                     \tag{2}
$$
第一式对常数、球面上一片的所有分离磁词成立，亦可取单个 $\epsilon,\Theta$。本节撇号为普通半径导数。

固定接触点 $Rn$，$\ell$ 在大球面有二次代表，且 $\ell(\epsilon)=0$。在该点的小球内 $G_R$ 是[热曲率律](ijet.md)所需的泛函。荷的共同平移导数为零，其余两项可把导数转给远处标量，固定 $R$ 的 $c(R),D(R)$ 不微分。对附近的热点 $y$ 有
$$
                      G_R(\epsilon(y))=f(|y|)-c(R)K(|y|).
$$
因此法向一阶读数为 $c'(R)K(R)\ne0$。同一实际场上任意半径的法向比值必须一致，得到
$$
       \boxed{\qquad r\,\frac{c''}{c'}+2r\,\frac{K'}K=\tau_X
                        \qquad(0<r<\infty).\qquad}                  \tag{3}
$$
这里对半径的常数来自**同一个场内各球面零条件间的线性关系**。没有假设把模型伸缩后仍是同一个场。事实上 (3) 只用到 (2) 第一式及热荷为零，未用 $D$ 的幂律。

## 3　一个精确的正平方和

改用 $t=\log r$，圆点表 $\partial_t$。取[反射残差 (3)、(5)](masscontrast.md)的变量
$$
         z=-\dot c/c,\qquad u=\frac{r^3 f(r)}{\int_r^\infty s^2 f(s)\,ds},
                      \qquad p=-\partial_t\log(rK).
$$
三者在 $M$ 上连续，有共同正下盖和有限上盖。由 (2)、守恒与正矩阵质量谱，
$$
         \dot z/z=z+u-3,\quad
         \dot u/u=2+u-p-z,\quad
         p-\dot p\ge 2zu .                                        \tag{4}
$$
具体说，$Y=f/u$ 满足 $\dot Y=-3Y-f$，守恒给 $\dot V=3\dot cY$，纯六次使 $2V=zcY$。按质量谱用热列和扣热迹列作正交单位化，$rm$ 在热列上的方差为 $p-\dot p$，投到另一列所给的下界为 $z^2 f^2/(KV)=2zu$。这就是[局部指数稿 (3)][slope]所用部分。

现在 (3) 给
$$
       \tau_X=\dot z/z-z-1-2(p+1)=u-2p-6 .
$$
故 $B=2p-u$ 为轨道常数。令 $a=(7-B)/3,\ d=3-a$，则
$$
      \partial_t\log z=(z-a)+(u-d),\qquad
      \partial_t\log u=-(z-a)+(u-d)/2 .
$$
两个交叉项符号相反。特别
$$
      \boxed{\quad
        \partial_t\big(z-a\log z+u-d\log u\big)
                    =(z-a)^2+\tfrac12(u-d)^2 .
      \quad}                                                       \tag{5}
$$
势在整轴有界，故两端各有一列时间使平方和趋零。由正下盖 $a,d>0$，两端的势都趋于同一值，单调性迫使 $z=a,\ u=d,\ p=5-2a$ 恒成立。此步甚至不用遍历性。

最后 $K$ 是指数 $1+p$ 的纯幂。滑动热幂 $1<d_-\le d_+<2$ 给 $1<p<3$，故 $1<a<2$。但
$$
            p-\dot p-2zu=5-8a+2a^2<0 ,
$$
违反 (4)。矛盾，证 (1)。

## 4　为什么低阶谱本身不够

[解析周期例](iscycle.md)说明即使在纯六次残差下，仅靠若干阶的正谱限制及滑动平均也可留下强烈的周期运动。[谱峰](ispeak.md)和[传播迟滞](isdelay.md)给高阶谱的独立限制。主证完全避开了估计这些峰的成本。要取得 (3)，需要的是对任意分离面磁词的精确等号。它初看只比二点等号多一批测试，却允许把同一法向消去式独立施到两条腿，从而消掉剩余的振荡自由度。

[slope]: ../../20261214-fixed-point-subtraction/work/slope.md
