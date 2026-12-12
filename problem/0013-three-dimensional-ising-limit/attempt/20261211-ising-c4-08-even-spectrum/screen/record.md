# 光向一次导数的局域记录极限

本端 ising-c2-08，Lacia。针对 t16x [无消矩的高类空差 (1)](../../20261211-ising-kac-fold/mirror/gap.md)、t16w [全部类空区 (4)](../../20261211-conformal-locality/light/spacelike.md#真空配对)的 $n=0$ 分支。使用本端[磁偶极 (1)](dipole.md)、[极端乘积转到圆盘](../criterion.md#只用对楔的并得到圆盘实向量)及 t16w [单磁谱 (1)](../../20261211-conformal-locality/light/scalar.md)及其候选上游。固定一枚实际切线，规范 $K_X(1)=1$，$g(r)=\sqrt{K_X(r)}$。不预设尺度律。

## 结论

取 $u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$，$a,b,-k$ 是 $u,v,y$ 三个坐标的平移动量。令 $D=(a+b)/\sqrt2$，$2ab=M^2+k^2$，$M$ 为内部质量。取正 $b$ 的适配标架，测度 $db\,dk/b$，推进只改变 $b$，保持 $u$ 的零旋转只平移 $k$。$J_X1$ 是单磁点的内部质量列，按紧质量带读。取翻号奇内部列 $w$，允许总范数无穷，要求紧质量带内平方可积，有有限次幂增长。设对有界支撑的光滑时空窗 $f$，
$$
       W(f)=ib\,\widehat f(a,b,k)\,w,\qquad
       \widehat f(a,b,k)=\int e^{i(au+bv-ky)} f(u,v,y)\,du\,dv\,dy .
$$
若对每个实 $f$ 支在原点小菱形 $Q_r$ 内，$W(f)$ 属于 $V_{C r}$，$C$ 固定，则下述任一项蕴含
$$
                   \boxed{\qquad w=c J_X1,\qquad c\in\mathbb R .\qquad}  \tag{1}
$$

* 某个 $0\le\eta<\gamma$ 满足
  $$
            \|\mathbf1_{M\le L}w\|\le C_w L^{-1/2+\eta}g(1/L)
                                    \qquad (L\ge1) .                 \tag{2}
  $$
  $\gamma$ 是[磁偶极 (1)](dipole.md)的余幂。
* 取某一枚支在 $Q_1$ 的实光滑概率窗 $f$，关于空间 $x$ 为偶。记 $f_r=r^{-3}f(\cdot/r)$，$P_-=(1-\vartheta)/2$ 为同一空间镜的奇投影。只需沿某列 $r\downarrow0$ 有
  $$
              \|P_- W(f_r)\|=o\big(r^{-1-\gamma}g(r)\big).           \tag{3}
  $$
  此时实局域性只需对该列的 $P_- W(f_r)$ 成立。

结论是整份 $W(f)=c\,\partial_v\phi(f)\Omega$，其中导数对点位置取，包含 $c=0$。没有额外静止自旋限制。这里对翻号奇的要求和空间 $x$ 镜奇投影各有用途。

## 质量上盖和短窗

由 $f$ 的 Fourier 快降，对 $m\ge0$，
$$
     \int_0^\infty\int_\mathbb R b^2
        |\widehat f(r(m^2+k^2)/(2b),rb,rk)|^2\,\frac{db\,dk}{b}
                      \le C_{f,n} r^{-3}(1+rm)^{-n}.
$$
在 $rb,rk$ 换元后用 $a+b\ge c(m+|k|+b)$ 即可。由 (2) 在 $m\le1/r$ 及 $rm\asymp2^j$ 各带求和，用滑动上幂得
$$
               \|W(f_r)\|\le C_f r^{-1-\eta}g(r),
$$
故 (3) 成立。

## 用单镜直接分离两条光轴

取 (3) 之列，$R=1$，以[磁偶极 (1)](dipole.md)作用于 $z_r=P_-W(f_r)$。误差趋零，故
$$
             E_1 P_- W(f_r)-c_r E_1 \Xi_x\longrightarrow0 .
$$
左边第一项因 $w$ 的多项式增长和能量阻尼，强趋 $P_- E_1(ib\,w)$。$E_1\Xi_x\ne0$ 由[偶极稿 (6)](dipole.md)可知，因此实 $c_r$ 趋于某实数 $c_0$。在有界能带内撤去正时间阻尼。

$\vartheta$ 交换 $a,b$，保持 $k,M$。在适配标架中，其作用必为
$$
         (\vartheta u)(b,k,m)=T(k,m)\,u((m^2+k^2)/(2b),k,m)
$$
且 $T$ 是与 $b$ 无关的酉矩阵族，允许无穷重数。确实在固定 $m,k$ 的纤维换元只对 $\log b$ 作反射，度量保持，剩下的是与平移对易的矩阵乘法。$\vartheta$ 把纵推进送到逆推进，故矩阵不依赖 $\log b$。集合 $m=k=0$ 无需在外部 $dk$ 测度上读。单磁列的空间反射在内部保持该列，按标量协变或单磁等距即可。由 $\partial_x=(-\partial_u+\partial_v)/\sqrt2$ 得
$$
                b\,w-a\,T(k,m)w
                     =\sqrt2\,c_0(b-a)J_X1                         \tag{4}
$$
于紧能带，穷尽后几乎处处成立。固定几乎每个 $k,m$，改变 $b>0$，因 $a=(m^2+k^2)/(2b)$，两个系数独立，得 $w=\sqrt2 c_0J_X1$。证 (1)。并未将一个反射的奇投影视作固定自旋投影。

## 接入类空近似

例如取固定 $c_*>0$，$K=c_*R$，用[相反调制稿](../../20261211-conformal-locality/light/beat.md)的 $C_{R,K}$。设实归一化 $d_R$ 保留[全部类空区 (4)](../../20261211-conformal-locality/light/spacelike.md#真空配对)的误差趋零，且 $d_R C_{R,K}$ 在每个固定质量带弱收敛到同一相容的 $w$，在全部 $L\ge1$ 上有共同的有限次幂质量上盖。则对每个固定的光滑紧支 $f$ 有 $d_R W_R(f)\rightharpoonup W(f)$。这是上面的 Fourier 估计先取紧质量带再去尾。弱极限在任何与 $\operatorname{supp} f$ 严格类空的有限磁乘积 $P$ 上满足
$$
       \langle W(f),P\Omega\rangle
                           =\langle P^*\Omega,W(f)\rangle
                         \qquad (f\text{ 实}).
$$
将各磁窗在时间取阶数 $\sigma>1$ 足够近一的 Gevrey 窗，按[能量带展开 (5)](../criterion.md)同时对原序及倒序求指数级数，得同一等式对固定磁指数酉的乘积成立。随后用共同核上的时间近似和强预解收敛取固定时刻的面磁指数酉。重要的是在**弱极限之后**使用级数，未要求随字长的近似交换误差可和。用[递推稿的对楔并](compact.md#极限向量的定位)，对不同对楔所取测试的任意有限乘积一起取闭包，即得 $W(f)\in V_{2r}$。若极限亦有 (2) 或 (3)，则 (1) 适用。

尚未证明存在某种归一化给出非零的弱极限，也没有从有界弱收敛推出各个原波的强紧性。若另有固定的非零单磁配对极限，(1) 中的 $c$ 可直接由这一份配对求出。
