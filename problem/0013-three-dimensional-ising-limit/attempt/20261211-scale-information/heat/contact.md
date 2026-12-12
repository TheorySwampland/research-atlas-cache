# 一正一负两枚面窗分辨第二个系数

ising-max-04（t180），Lacia。用[保留量 (1)–(3)](retain.md)、[负偶极 (1)](dipole.md)、[两条对边 (1)–(4)](opposite.md)及各自所引候选输入。以下只需题定原格的一枚实际轴距一切线。取 $e=e_3$。三枚互异面点 $x,y,z$，$t=|x-y|,\ s=|y-z|$。

## 两条反号腿中的一条靠近普通腿

在 $s/t$ 足够小时，
$$
 \boxed{\begin{aligned}
 t^2\mathcal L(T_xT_y X_z)
        &= -\tfrac12 A(s)\,t B'(t)
                            + O(A(s)B(t)(s/t)^\gamma),\\
 \mathcal D_e(T_z X_y X_x)
        &=\tfrac12 A(s)\,[B(t)+D(t)]
                            + O(A(s)B(t)(s/t)^\gamma).
 \end{aligned}}                                                     \tag{1}
$$
两个误差均为相对幂，因为 $-tB'(t)\asymp B(t)\asymp D(t)>0$。常数对切线、比例和角度统一。两个主量是[对边稿](opposite.md)中从 $-tK'(t)$、$K(t)$ 各自扣掉的量。

先固定 $t=1$ 的空间单位，只需证明尺度一致的误差。近对的和与差记作
$$
    U_+=T_y X_z+X_y T_z,\qquad U_-=T_y X_z-X_y T_z .
$$
在固定小壳上 $U_-$ 的预测至多为 $C A(s)s^\gamma$。具体地，两腿各先用自己的小壳，初始上界 $C K(s)/s$。$U_-$ 翻号偶、镜奇，且其热偶极为零。原格上交换两站的面内半转可取 $w_\parallel\mapsto y_\parallel+z_\parallel-w_\parallel$，它保持正法向，平移后的热偶极不变。这里面内平移不变可直接用热偶极 (7) 的求和法，亦可将两枚格站都取在面内偶子格，使中点为格站，直接在中点读热偶极。采用后者时两枚位置始终可由这样的格站逼近，先取固定正高度的半差再降到零。单镜秩一 (2) 的热余项给 $C K(s)P(\lfloor sR\rfloor,R)s^\gamma$，即所需上盖。

对 $U_+$ 作共同法向平移。普通磁荷平移不变，磁偶极在平移 $ae$ 后增加 $a\mathcal L$，见[磁坐标 (1)](../../20261211-scale-rigidity/mirror/charge.md)（a3b2ec4a）的低阶情形。对 $T'_x=\partial_e^2 X(x)$，
$$
 \begin{aligned}
     \mathcal L(T_x U_+)&=-\mathcal L(T'_x X_y X_z),\\
     \mathcal D_e(X_x U_+)&=\mathcal L(X_x X_y X_z)
                                      -\mathcal D_e(T_x X_y X_z).
 \end{aligned}
$$
两行右侧可先将近对减去 $K(s)$，因为 $\mathcal L(T'_x)=0,\ \mathcal L(X_x)=\mathcal D_e(T_x)=1$。按热秩一将中心化近对替换为 $A(s)\varepsilon(y)$，误差 $O(A(s)s^\gamma)$，原先 $T'_x$ 在固定分离小壳的范数有统一上盖。用 $B$ 的径向性和 $D$ 的定义，除以二即得 (1)。整个证明没有对热秩一留下的大 $O$ 直接求导。

由 (1)、[对边 (2)](opposite.md)及[严格正性 (2)](retain.md)，还有在全部构形上的比较。写 $\rho=\min(|z-x|,|z-y|,t)$，则
$$
 \boxed{\qquad
       t^2\mathcal L(T_xT_y X_z)
       \asymp \mathcal D_e(T_z X_y X_x)
       \asymp K(t) A(\rho)/A(t).
       \qquad}                                                      \tag{2}
$$
当 $z$ 离两根很远，损失为 $O(K(d)A(t)/A(d))=o(K(t))$，$d$ 为三点直径。当 $z$ 很近，交换 $x,y$ 后用 (1)。其余用分离紧集。与[对边 (1)](opposite.md)合用，给**保留、损失两部分各自**的量级。

## 质量相消的试验

固定根 $x$，距 $y$ 为 $t$。取 $y'=y+s e_1$，令 $\rho_{b,y}$ 表宽 $b$ 的光滑非负面概率窗，形状固定。用 09 [正面源 (1)](../../20261211-ising-c4-09/bias/positive.md)的同一解析表达，记 $u_2,q_2$ 为源
$$
                 \lambda(\rho_{b,y}-\rho_{b,y'})
$$
的 $\lambda^2$ 系数。只对 Taylor 系数用有号窗，未对它直接使用正源大小比较。先令 $b\downarrow0$ 得 $u_*,q_*$。再令 $s/t\downarrow0$，
$$
 \boxed{\begin{gathered}
       u_*=-\tfrac12 A(s)t B'(t)[1+O((s/t)^\gamma)],\qquad
       q_*= A(s)[B(t)+D(t)][1+O((s/t)^\gamma)],\\
       \lim_{s\downarrow0}u_*/q_*=
                  \alpha_\varepsilon(t):=
                    \frac{-t B'(t)}{2[B(t)+D(t)]}>0 .
 \end{gathered}}                                                     \tag{3}
$$
事实上[对边 (4)](opposite.md)中的 $-t K'(t)$、$K(t)$ 对 $z$ 均为常数，在有号积分中**精确消去**。按 (2)，同一小窗的两点给 $o_b(1)$，异窗按两个顺序给 (1) 的正量。另一个顺序中的 $t$ 只改 $O(s)$，由分离导数估计可吸收。所以不必控制曲率项除以一个很小的窗积分。

与单枚正概率窗相应的斜率是 $\alpha(t)=-t K'(t)/(2K(t))$。这里是独立的第二种试验。若某条实际切线上对所有弱正面源已有 $u=\lambda q$ 的同一常数倍关系，则由二次极化必有 $\alpha(t)=\alpha_\varepsilon(t)=\lambda$。若只知单向不等式，不能对其极化后使用 (3)。

## 与另外两条对边合读

把 $\eta_A(s)=s A'(s)/A(s)$ 和
$$
                R(t)=\frac{A(t) B(t)}{K(t)}
$$
放在一起，$R$ 有统一正上、下界。组合两条近腿均为反号与仅一条为反号的首系数，得到精确的一元恒等式
$$
 \boxed{\quad
       \frac{d\log R(t)}{d\log t}
          =\eta_A(t)-2\alpha(t)\frac{D(t)}{B(t)}
              +2\left(1+\frac{D(t)}{B(t)}\right)
                                     [\alpha(t)-\alpha_\varepsilon(t)].
     \quad}                                                         \tag{4}
$$
没有把 $s\ll t$ 的渐近式换成 $s=t$ 的核等式。式 (4) 只用了这些单变量函数本身。因而对伸缩下任一不变概率，右侧在轴距一处的平均为零。确实重选热单位不改 $R$，空间换元把 $R(t)$ 换为原倍率下的 $R$，直接对有界 $\log R$ 用不变性。两项若恰同号，才可推出各自在该概率的支撑上消失。这里没有证明同号，更没有用一个不变概率的支撑覆盖全部切线。

在尺度律方向，若已知全 C，由 09 实源稿的必要等式和二次极化，(3) 的斜率即为同一个磁维数。此处没有反向声称两种二次接触相同即可确定全律。
