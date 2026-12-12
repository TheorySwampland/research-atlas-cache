# 远角锥整个单位球上的真空态

固定一枚实际切线，沿用[所有余量的推进 (1)–(5)](summable.md)及其全部假设和记号。再用 c4-07 [趋零降频 (7)、(8)](../../../20261211-ising-c4-07-radial-comparison/bending/doppler.md)的多份降频估计和[整环平移](../../../20261211-ising-c4-07-radial-comparison/bending/translate.md)的推进后检测思路。下面不在外测试上要求平移导数，允许沿一个无界角锥同时操作任意多个尺度。

## 结论

记 $u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$，$y$ 为横坐标。固定 $K\ge1$，记 $r=-u$，取
$$
      \Gamma_K(L)=\{r>L,\quad L<v<Kr,\quad |y|<Kr\}.
$$
令 $\mathcal G_K(L)$ 为该开集内局部菱形代数生成的 von Neumann 代数。记 $\omega_0(C)=\langle\Omega,C\Omega\rangle$。对[可和推进稿](summable.md)的真实有侧波 $Z_R$ 与态 $\omega_R$，在全部 $R,L\ge2$ 上有
$$
 \boxed{\quad
  \sup_{\substack{C\in\mathcal G_K(L)\\ \|C\|\le1}}
       |\omega_R(C)-\|Z_R\|^2\omega_0(C)|
                           \le C_{K,N,f}(1+\log L)^{-N}
                     \quad(N<\infty).
       \quad}                                                        \tag{1}
$$
负侧取 $r=u$、用 $-v$ 替代 $v$ 也成立。特别对任何 $L_R\to\infty$，以及同一调制的任意两枚主波 $z_R(f)=b^2\widehat f c_R/d_R$，
$$
       \sup_{C\in\mathcal G_K(L_R),\,\|C\|\le1}
       |\langle z_R(f),C z_R(g)\rangle
                   -\langle z_R(f),z_R(g)\rangle\,\omega_0(C)|\to0 .
                                                                    \tag{2}
$$
这里 $f,g$ 可为固定 Schwartz 窗。由 t16w [撤一次导数 (4)](../../../20261211-conformal-locality/light/angle.md#撤去一次导数)，两槽还可分别取 $w_R(f)=ib\widehat f c_R/d_R$。取固定方向、固定开度的任意严格空间角锥
$$
        e\cdot\mathbf x>|t|+\epsilon |\mathbf x|+L_R,\qquad
               \epsilon>0,\quad |e|=1
$$
中整个单位球时也有 (2)，由 t16x [全群 (1)、(2)](../../../20261211-ising-kac-fold/mirror/entire.md)转回正 $x$ 方向，后者包含在某个 $\Gamma_K(c L_R)$ 中。可同样作固定 Lorentz 搬运。此末段只需上极限定性收敛。

## 将一个无界锥压向过去光射线

只写正侧。取
$$
      M=L^{1/20},\qquad B=L/M,\qquad
      D=\alpha_{-\log B} C,\qquad C\in\mathcal G_K(L),\quad\|C\|\le1 .
$$
推进后的区域满足
$$
                 r>BL,\qquad 0<v<Kr/B^2,\qquad |y|<Kr/B .           \tag{3}
$$
写 $\tau_\lambda$ 为沿 $v$ 轴增加 $\lambda$ 的平移共轭，$V_\theta$ 为可和推进稿 (4) 的零旋转酉。取 $n=\lfloor L^{1/3}\rfloor$，$\theta_i=i L^{-1/10}/n$，$1\le i\le n$。对不同 $i$，先将 (3) 沿 $v$ 平移任意 $|\lambda|\le L^{1/4}$，再作各自的零旋转，所得区域两两严格类空分离。这里允许各点处于任意不等的半径。

确实不计该平移时，零旋转后的每点除以 $r$ 后为
$$
    (-1,\ -\theta_i^2/2,\ -\theta_i)
                   +(0,\ O_K(B^{-1}),\ O_K(B^{-1}))
$$
（按 $u,v,y$ 次序）。因 $2\,du\,dv-dy^2$，两个不同的主项内积为 $(\theta_i-\theta_j)^2/2$，最小间隔平方至少 $L^{-13/15}$，而 $B^{-1}=L^{-19/20}$。各点自身类空，故未平移时两点间隔平方至多 $-c L^{-13/15}rr'$，只须 $L$ 足够大。零旋转保持 $v$ 轴，添上两次平移至多改变 $4L^{1/4}(r+r')$，由 $r,r'>BL$ 远小于前式绝对值。由局域性及强极限可同时对区域生成的整个代数使用对易。

## 零向降频与整段平移

谱锥给 $0\le b\le\sqrt2 A$，$b$ 是 $v$ 平移的生成元，与全部 $V_\theta$ 对易。取 Schwartz 核 $\kappa$，按正指数其 Fourier 支撑在 $[-4,-1/2]$。对 $d\ge L^{-1/10}$，令
$$
      F=\int d\,\kappa(d\lambda)\tau_\lambda D\,d\lambda,\qquad
                F_i=V_{\theta_i} F V_{\theta_i}^* .
$$
它们都将 $b$ 降至少 $d/2$。在 $|\lambda|\le L^{1/4}$ 截断，代价为任意 $O_P(L^{-P})$，因为 $d L^{1/4}\ge L^{3/20}$。因此 $i\ne j$ 时
$\|[F_i,F_j^*]\|\le C_P L^{-P}$，对所有 $d$ 一致。记 $Q_H=\mathbf1_{b\le H}$，取 $H=L^{1/10}$。按趋零降频稿 (8) 有
$$
           \left\|Q_H\sum_i F_i^*F_i Q_H\right\|
                                   \le C_\kappa(1+H/d).            \tag{4}
$$
为清楚起见，置 $T=\sum_iF_i^*F_i$，$t(H)=\|Q_H TQ_H\|$。对 $Q_H$ 内单位向量 $\xi$，在
$\langle\xi,T\xi\rangle^2\le\|T\xi\|^2$ 中交换中间的 $F_i F_j^*$，对角费用 $2\|\kappa\|_1^2\langle\xi,T\xi\rangle$，非对角至多 $C_P n L^{-P}\langle\xi,T\xi\rangle$。剩余项由 Cauchy 上盖为 $\sum_{i,j}\|F_j F_i\xi\|^2\le t(H-d/2)\langle\xi,T\xi\rangle$。迭代至负能带即得 (4)。

由 $Z_R$ 的一致一阶能量图及[零旋转模 (4)](summable.md)，每个 $i$ 有
$$
          \|F Z_R\|
             \le \|F_i Q_H Z_R\|+C_{\kappa,f}(H^{-1}+L^{-1/10}).
$$
平方平均后由 (4) 得
$$
         \|F Z_R\|\le C_{\kappa,f}
                   \left(\sqrt{(1+H/d)/n}+L^{-1/10}\right)
                           \le C_{\kappa,f} L^{-1/15}.              \tag{5}
$$
正转移在期望中取伴随处理。由此推得
$$
           \sup_{|\lambda|\le 3M}
                 |\omega_R(\tau_\lambda D-D)|
                                  \le C_{K,f} L^{-c},\qquad c>0 .   \tag{6}
$$
具体取实偶 Schwartz 低通核 $\psi$，$\widehat\psi$ 支在 $[-2,2]$ 且在 $[-1,1]$ 恒一。记 $\psi_d(t)=d\psi(dt)$。在 $d=L^{-1/10}$ 时，卷积后函数的平移差至多 $C d M$，由核的一阶导数给出。把 $d$ 连续翻倍至 $d\ge L^{1/10}$，相邻核之差为正负两个固定频率片的缩放。对零点和 $\lambda$ 点分别应用 (5)，后者只须在 (3) 的平移截断中允许额外 $3M$，不影响严格类空。共付 $C(1+\log L)L^{-1/15}$。最后以 $Z_R$ 的一阶能量图撤去最细卷积，代价 $C L^{-1/10}$。例如可取 $c=1/30$。

## 同一调制上一直搬到无穷远

把原区域沿 $v$ 增加 $3L$，两根正余量仍至少 $L$。对 $C$ 和 $\tau_{3L}C$ 分别用[可和推进 (2)](summable.md)，在快度 $-\log B$ 时两者恰差 $\tau_{3M}$。由 (6)，
$$
           |\omega_R(\tau_{3L} C-C)|
                       \le C_{K,N,f}(1+\log L)^{-N} .               \tag{7}
$$
再取一次固定快度 $-\log2$，额外费用同阶。合成作用
$$
        C\longmapsto \alpha_{-\log 2}\tau_{3L} C,\qquad
         (r,v,y)\longmapsto (2r,(v+3L)/2,y)
$$
把 $\mathcal G_K(L)$ 送入 $\mathcal G_K(2L)$，因为 $(K+3)/4\le K$。这一单边角条件避免了多次纵向推进后必须控制静止自旋的代价。写 $C_0=C$，$C_{j+1}=\alpha_{-\log 2}\tau_{3\cdot 2^j L} C_j$。真空态保持不变，且
$$
         \sum_{j\ge0}|\omega_R(C_{j+1}-C_j)|
                       \le C_{K,N,f}'(1+\log L)^{-N}
$$
由 (7) 使用 $N+2$。这里**没有取 $R$ 上极限再作无限求和**。

固定 $R$，$C_j$ 在弱算子拓扑趋于 $\omega_0(C)\mathbf1$。任一聚点与每个固定局域元对易，因两根光向余量都趋于无穷。实时间网不可约，例如由 t16x [楔与菱形 (1)、(5)](../../../20261211-ising-kac-fold/modular/wedge.md)及真面表示，任一这样的元与全部面乘法对易，必为乘法，且与每一小片的重采样投影对易，因而只读无穷远尾资料。等价地可用两半面及[单面重建的纤维分解](../../fk/single.md)和面尾平凡性。下段给出一个只用乘法和物理时间的验证。故聚点为标量，由真空期望确定。取 $j\to\infty$ 得 (1)。负侧用 $r=u,-v$，上面的内积公式和零旋转均不变，沿 $-v$ 平移，降频改取相反核。用 $Z_R$ 的正图近似、极化及固定 Schwartz 窗逼近即得 (2)。

不可约性还可直接核对。局域网的对易代数 $\mathcal A'$ 在物理时间共轭下不变，且含于全体面乘法构成的交换代数。若 $H\in\mathcal A'$ 自伴，则
$\langle H\Omega,e^{it A} H\Omega\rangle$ 是两个对易自伴元乘积的真空期望，为实数。正谱性故迫使 $H\Omega$ 仅有零能量，按空间谱锥和真面平移混合性必为常数。$H$ 为乘法，得 $H$ 本身为标量。

**范围**　这里给一枚角锥中整个单位球的态距离，因而允许单锥内跨越任意多个环。没有从各方向的这种距离直接断言互相背向的多锥并集也有相同距离。
