# 四阶角投影的谱界及对数发散由哪一号承担

## 1　结论

沿用[单真空稿 (1)–(5)](modecost.md)的记号和全部候选前提。下面证明其中的奇异值断言，并稍作加强。若 $\partial_j H_h$ 在 $\{\chi\ne0\}$ 内一点不为零，则有一个固定符号 $\varsigma\in\{+,-\}$，使
$$
               \lambda_n^\varsigma(D_j)\asymp 1/n\qquad(n\ge1).
                                                                    \tag{1}
$$
这里记相应一列特征值的模。若 $\partial_j H_h$ 在该开集变号，则两列都满足 (1)。若在 $\chi$ 的整个支撑的某个邻域上 $\partial_j H_h=0$，则 $s_n(D_j)\le C n^{-1-\eta}$。一般都有 $s_n(D_j)\le C/n$。所有结论为纸面候选。

## 2　不损失幂的径向微分

需要[单真空稿 (4)](modecost.md)的可微余量版本。置 $l=|x-y|$，$\lambda(l)=G(l)\gamma_X(l)$。缩小正数 $\delta$ 后，对任意固定阶 $a,m$，
$$
 \begin{split}
    |(l\partial_l)^a\lambda(l)|&\le C_a l^3 G(l),\\
    \left|(l\partial_l)^a\partial_c^m
           \left(U_j(c,l)-\tfrac{2}{45}\lambda(l)\partial_j H_h(c)\right)
                  \right|&\le C_{a,m} l^{3+\delta} G(l).
 \end{split}                                                       \tag{2}
$$

补充第一行的证明，避免假设某条切线有齐次律。在 $l\in[1/2,2]$ 取两条正交短弦的普通乘积之差，令第三轴垂直于该平面，与 $L e_3$ 处的 $S_{11}-S_{22}$ 配对，再除以相应两份剪切分量的二点。记比值为 $f_L(l)$。按[单真空稿第 2 节](modecost.md)，
$$
      |f_L-\lambda|\le C L^{-\delta_0},
            \qquad |\partial_l^k f_L|\le C_k L^3
$$
于稍大的固定正紧段，$\delta_0>0$。后式用了分母 $\gtrsim L^{-6}$、远处半径 $cL$ 的应力预测 $O(L^{-3})$ 以及两端磁点在各自固定小球外的任意阶差分上盖。各常数在实际切线上一致。[原格模板第 2、5 节](area-loss.md)给应力预测及其分离配对连续性，单位定标与同稿相同。在 $L=2^i$ 的相邻差上，零阶有 $C 2^{-i\delta_0}$，任意固定高阶有 $C_k 2^{3i}$。用足够高阶差商插值，在指定的 $a$ 阶仍有 $C_a 2^{-i\delta_0/2}$，可逐项求和。这给单位尺度的任意阶界。把长度 $s$ 当成一，磁场除以 $\sqrt{G(s)}$、应力乘 $s^3$，则新真空的 $\lambda(l)$ 为旧 $\lambda(sl)/(s^3G(s))$，由伸缩及变缓冲系数唯一性。故得到任意长度的第一行。

第二行对任意 $m$ 已有零阶径向界。若把 $l$ 放到单位片，其任意预置阶径向导数的粗界是 $C_{a,m}G(l)$，由两枚磁点分别在半径 $cl$ 处外投影并用磁点差分。共同平移导数只落在远窗，不用缩小其尺度。再次高阶插值即可，$\delta$ 可取零阶余幂的一半。

## 3　由频率小立方到逐阶上界

记 $\theta=0$，在 $\partial_j H_h$ 于相应邻域消失时可取某个小 $\theta>0$。后一种情形下当 $l$ 小时，若 $\chi(x)\chi(y)\ne0$ 则中点总在该邻域。以 $\langle p\rangle=1+|p|$ 表示频率大小。按[局部有效作用 (6)](modeorderinverse.md)的证明，在频率核采用 $e^{-ipx+iqy}$，从 (2) 得
$$
    |\partial_{p,q}^a\widehat A_j(p,q)|
        \le C_{a,N}\langle p-q\rangle^{-N}
                   \langle p\rangle^{-6-\theta}G(1/\langle p\rangle).
                                                                    \tag{3}
$$
理由是共同平移任意阶分部给第一份衰减，半径 $l$ 的二幂片贡献至多 $C_k l^{6+\theta} G(l)(1+|p|l)^{-k}$。频率导数只乘支撑有界的空间多项式。使用磁滑动幂求和即可。

将 $p,q$ 分别落在以 $u,v\in\mathbb Z^3$ 编号的单位立方里。对未除 $W$ 的小块在稍大立方上先作光滑截断再展 Fourier 级数，(3) 给出任意阶快速下降的秩一系数。特别各块的迹范数至多是 (3) 右侧换 $u,v$，总和收敛，因为 $6-2\beta>3$，得 $A_j$ 为迹类。再把两侧除以 $\sqrt W$，只用它们在相应立方上的乘子范数，低频也无困难。按谱比较及滑动幂，所得各块允许以秩 $m\ge0$ 逼近，误差范数至多
$$
        C_{N,k}\langle u-v\rangle^{-N}
            \langle u\rangle^{-3-\theta}(1+m)^{-k} .                \tag{4}
$$
实际上在截断的双级数中取频率大小 $O(m^{1/6})$ 的前至多 $m$ 项即可。位移带来的固定幂代价预先由增大 (3) 的 $N$ 吸收。

为免在临界阶数三处多出对数，取 $L\ge1$，令
$$
         m_{u,v}=\left\lfloor
                (L/\langle u\rangle)^2 \langle u-v\rangle^{-4}
                          \right\rfloor .
$$
总秩 $O(L^3)$。在 $\langle u\rangle\le L$ 取 $2k>3+\theta$，$N>4k+4$，代入 (4)，每个块误差至多 $C L^{-3-\theta}\langle u-v\rangle^{-4}$。在 $\langle u\rangle>L$ 直接同界。块 Schur 估计完成 $s_n(D_j)\lesssim n^{-1-\theta/3}$。

## 4　一枚实窗固定谱号

取 $\partial_j H_h$ 与 $\chi$ 均离零的内小立方。以下小窗在该立方内测量。先取一枚非零位移单位向量 $e$ 及支于半径 $\epsilon$ 小球的光滑非负概率窗 $v_\epsilon$。置 $\psi_0=v_\epsilon-v_\epsilon(\cdot-e)$，这枚窗的零阶矩为零。为了保留对角符号又使非对角行和可和，先测两枚小球之差，再加上远处的矩补偿。由 $\lambda$ 各尺度同号、$|\lambda(r)|\asymp r^3 G(r)$，取 $\epsilon$ 足够小，得对全部 $b$，
$$
     \iint \psi_0(Y)\psi_0(Z)\lambda(b|Y-Z|)\,dY\,dZ
               \quad\text{有与 $\lambda$ 相反的符号，模}\gtrsim b^3G(b).
                                                                    \tag{5}
$$
同球项相对付 $C\epsilon^{3-2\beta}$。取固定光滑紧支函数 $q_\nu$，其中 $\nu$ 遍历总次数一、二的三维多指标。在全部总次数不超过二的矩中仅 $\nu$ 矩为一，其它为零，由有限多项式线性独立可取。置
$$
  \psi(Y)=\psi_0(Y)-\sum_{1\le|\nu|\le2}
          \left(\int Z^\nu\psi_0(Z)dZ\right)R^{-|\nu|-3}q_\nu(Y/R).
$$
$R$ 取很大且固定。于是 $\psi$ 消去全部二阶及以下矩。新增项自配对相对上盖 $C R^{-2} R^{3-2\alpha}=C R^{1-2\alpha}$。与 $\psi_0$ 交叉时利用其零总量。函数 $Y\mapsto\lambda(b|Y|)/(b^3G(b))$ 在半径 $C R$ 内梯度上界 $C R^{2-2\alpha}$，由 (2) 和小半径的 $2-2\beta>0$。故交叉项相对上盖也是 $C R^{1-2\alpha}$。严格的 $2\alpha>1$ 保证可取 $R$ 使 (5) 对 $\psi$ 仍成立。可再把 $\psi$ 固定归一为二次范数一。

以 $\psi_{x,b}(y)=b^{-3/2}\psi((y-x)/b)$ 在内立方铺间距 $M b$ 的网，$M$ 大于窗的固定直径两倍。由 (2)、(5)，$A_j$ 的对角有统一符号
$\varsigma=-\operatorname{sign}(\gamma_X\partial_j H_h)$，模至少 $c b^6 G(b)$。两中心相距 $l\ge Mb$，两端各作三阶 Taylor 余项，非对角元模至多
$$
         C b^9 l^{-3}G(l)
               \le C b^6 G(b) (l/b)^{-3-2\alpha}.
$$
两端三阶共六阶，用 (2) 支付。行和足够小。真空方差在同一网格上的算子范数至多 $C b^3 G(b)$，对角用磁二点的局部可积性，非对角同法每项至多 $C b^9 l^{-6}G(l)$。故把网格空间用 $W(D)^{1/2}$ 映入体 $L^2$，所得至少 $c_M b^{-3}$ 维空间上，$\varsigma D_j$ 的 Rayleigh 商下盖为 $c b^3$。取 $b$ 为小固定常数乘 $n^{-1/3}$，由极小极大原理得 (1)。变号时分别用两块，无需控制它们间的交叉项。

