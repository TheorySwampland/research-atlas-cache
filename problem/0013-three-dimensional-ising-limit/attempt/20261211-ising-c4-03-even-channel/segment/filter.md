# 用双楔的定量逼近控制旋转余项的低壳和

本端 ising-03，Lacia。2026-12-12 UTC。取[单壳稿 (1)–(6)](turn.md)、[变形楔 (3)–(4)](../seam/barrier.md#把一枚紧集放在变形楔的类空补)、08 [应力图 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/operator.md#结论)、02 [单位变换与质量上盖 (3)](../../20261211-ising-c4-02-entropy/balance/ward.md#有界质量嵌入)及全部上游候选。实际切线的单位轨道窗及测试 $x$ 同单壳稿。下文不用位置概率的纯奇异性。两楔代数均指物理楔及对楔。

## 结论

用 $\Lambda=b\rho$ 表完整位置概率乘纵向动量，$\Lambda=0$ 于 $b=0$。$x$ 的谱积分记为 $\mathbb E_x$，不要求单位化。固定
$$
  \omega(c)=(1+c^2)^{-m_0},\qquad
  F_p(d)=\mathbb E_x\int_{\mathbb R}
      \omega(c)\min\!\left(1,\frac{p\Lambda([c-1/p,c+1/p])}{d}\right)dc ,
          \qquad d>0 ,
$$
$m_0$ 为充分大的固定整数。特别 $F_p(d)\le C_x\min(1,d^{-1})$。下文用 $\|\cdot\|_{(2)}$ 表带 $\omega(c)dc$ 的 Hilbert 二次范数。令 $T_f=[N,H_f]-[a,H_{l_f}]$，$f(y)=\psi(p(y-c))$，$\psi$ 属于给定 Schwartz 有界集。存在 $\eta>0$ 使
$$
 \boxed{\quad
 \|\mathbf1_{\{A\le a\le 2A\}}T_f x\|_{(2)}
        \le C p\big(p^{-\eta}+ F_p(p^3/A)^\eta\big)
                        \qquad(p^2\le A\le p^6).
       \quad}                                                        \tag{1}
$$
这里不投 $b$ 带。用 $A\in[p^2,p^4]$，$d=p^3/A$，得
$$
 \boxed{\quad
 \|(1+a/A)^{-1/2}T_f x\|_{(2)}^2
   \le C p^2\left(1+\sum_{j\ge0} F_p(2^j d)^{2\eta}\right).
       \quad}                                                        \tag{2}
$$
尤其 $A\le p^3$ 时，右端至多 $Cp^2$。用单壳稿本身在这一段求和会多一个 $\log p$。式 (1)–(2) 对一枚同侧的推进 Gaussian 测试及其有限复张成都成立，右侧用这份 $x$ 的谱积分。反侧同证。

## 直接构造两楔测试

写
$$
     \alpha=a/A,\quad \beta=bA/p^2,\quad \lambda=k/p,\quad m=M/p,
        \qquad d=p^3/A,\qquad 2\alpha\beta=m^2+\lambda^2 .
$$
相应几何单位为 $(Au,p^2 v/A,p(y-c))$。轴标签不变。在固定 $A$ 壳乘上 $\chi(a/A)$，取 $\chi$ 为支在正紧带、所需壳上恒一的光滑窗。按单壳稿 (2)，除去 $p$ 后要控制 $R_x$ 作用在下列参考波上，
$$
 w=\exp[-(\log\alpha)^2]\,\widehat{\psi''}(\lambda)
                                    \partial_\lambda Q(m,\lambda) .
                                                                    \tag{3}
$$
这里 $\partial_\lambda$ 固定 $m$。参考波回原单位带 $p^{-1} e^{-ikc}$，见[剪切稿 (1)](shear.md#结论)。所换掉的 $\chi$ 用 $\chi(\alpha)\exp[(\log\alpha)^2]$ 乘回，把该固定光滑乘子从 $R_x$ 前移至后或逆向，因 $[a,R_x]$ 有界，费用 $O_x(A^{-1})$。

在新单位中以 $\mathcal T_{\mu\nu}$ 表相应真空应力的三列。适配轴有
$$
   2\alpha\beta Q=\mathcal T_{yy},\qquad
   \partial_\lambda\mathcal T_{yy}=-2\mathcal T_{uy}/\alpha .
$$
确实 $y$ 轴在静止空间为 $e_i'-(\lambda/m)e_z'$，$u$ 轴为 $(\alpha/m)e_z'$。于是
$$
   \partial_\lambda Q
        =-\mathcal T_{uy}/(\alpha^2\beta)
                -\lambda\mathcal T_{yy}/(2\alpha^2\beta^2) .         \tag{4}
$$
这一步利用的是同一横频的导数。对两枚相异频率的差，分母一般不会以这个方式同时分解。

给定 $0<\epsilon<1/2$，在 (3) 乘
$$
           b_\epsilon(\beta)
                =\exp[-\epsilon(\beta^{1/4}+\beta^{-1/4})].
$$
参考范数 $L^2(d\alpha\,dm\,d\lambda/\alpha)$ 中的误差至多 $C\sqrt\epsilon$。确实 $|1-b_\epsilon|^2\le C\epsilon(\beta^{1/4}+\beta^{-1/4})$，由
$|\partial_\lambda Q|^2\le C/(m^2+\lambda^2)$、$|\widehat{\psi''}|\le C_n|\lambda|^2(1+|\lambda|)^{-n}$ 直接可积。这里 $\alpha$ 端任意幂由对数 Gaussian 吸收。真实有限窗中同样成立。

将 (4) 的两个系数和上述横频、法向、纵向因子相乘，得到时空 Fourier 测试。在 $\alpha,\beta$ 的正半轴上它们分别有**两份** Schwartz 延拓到实轴。取复对数在上半或下半平面的相应分支，以正实轴为共同边值。含 $\alpha$ 的因子形如 $z^{-2}\exp[-(\log z)^2]$，含 $\beta$ 的形如 $z^{-j}\exp[-\epsilon(z^{1/4}+z^{-1/4})]$。后者的模在闭半平面内受
$$
             |z|^{-j}\exp[-c\epsilon(|z|^{1/4}+|z|^{-1/4})]
$$
控制，因 $|\arg z|\le\pi$。各固定阶导数只增加有限幂。因此原点处可平坦补零，两种边值的每个 Schwartz 半范数至多为 $\epsilon^{-1}$ 的固定幂。

在法向取下半平面、纵向取上半平面，逆 Fourier 窗支在 $u'\le0\le v'$，由闭合半圆积分即得，近原点绕小圆的积分趋零。交换两者得到对楔。两窗在边界上平坦。按实时间应力图，截到半径 $\epsilon^{-n}$ 内并删去距楔边界 $\epsilon^n$ 以内的部分，真空误差可取 $\le\sqrt\epsilon$，$n$ 为充分大的固定整数。具体对 (1) 型图上盖所需的有限阶数加两阶，以无穷端额外两阶权或边界处 Taylor 余项支付，微分截断产生的幂可用对应阶平坦性抵消。所取各半范数仍只有多项式代价。

把每侧所得复张量窗分实虚，分别取闭应力的有界右谱截断。由 08 应力图，截断上限取 $\epsilon^{-n'}$ 可保证真空误差 $\le\sqrt\epsilon$，因为对实窗 $D$ 的闭应力记为 $L_D$ 时
$$
        \|L_D\mathbf1_{\{|L_D|>T\}}\Omega\|
                        \le T^{-1}\|L_D^* L_D\Omega\|
                        =T^{-1}\|L_D^2\Omega\| .
$$
最后一步用实窗的对称性及公共光滑域。所需算子的局域归属可用有限个小菱形的并。更直接地，支撑外的有界对易代数保持每片闭应力的图，因而保持在这些定义域交上取和后的闭图。若使用该和的闭包而非公共光滑域的闭包，上式也成立，因有限个对称算子的和在交域仍对称并包含公共光滑域。将紧支窗分片时可用有限平滑单位分割，截断前的和在真空及二次作用上都用同一个整窗的图估计。因此不需按片数另付精度。

综上，在新单位的两楔分别有 $C_+,C_-$，真空波均距 (3) 至多 $C\sqrt\epsilon$，范数及支撑尺度至多 $C\epsilon^{-n_1}$，$n_1$ 固定。这里按实际切线的单位变换，使用所有相应的平移中心窗共同上盖。常数一致于上述横窗族。

## 变形楔的代价

记回原单位后的波为 $\widetilde w$。对 $C_+$ 用[变形楔稿 (3)](../seam/barrier.md#把一枚紧集放在变形楔的类空补)选 $h>0$ 和非负光滑紧窗 $\theta$，使其紧支撑的点都落在变形楔的类空补。可取 $h$、$\|\theta\|_\infty$ 及支撑半径均至多 $R=C\epsilon^{-n_2}$。事实上取 $h$ 为支撑半径的两倍加二，$u'+h$ 有正下界并至多为该半径的固定倍加常数。需盖的
$v'-(y'-z')^2/(2(u'+h))$ 在 $|z'|$ 大于半径的某个固定倍加常数时已经严格为负。

令
$$
        V=e^{-iha/A}\exp(iH_g),\qquad
                  g(y)=(A/p^2)\theta(p(y-c)).
$$
由变形楔稿的代数包含，$V A_0 V^*$ 与两份搬回的有界代表均对易。用该稿 (4) 得
$$
     \|R_x\widetilde w\|
        \le C_x\sqrt\epsilon+C\epsilon^{-n_1}\|(1-V)x\|.
$$
这一步只用 $x=A_0\Omega=D'\Omega$，未用纯奇异。平移误差至多 $R\|a x\|/A$。由 $|1-e^{it}|^2\le4\min(1,|t|)$，
$$
        \|(1-e^{i H_g})x\|_{(2)}^2
                  \le C(1+R)^{2m_0+2}F_p(d) .
$$
确实长度 $2R/p$ 的区间可由 $O(1+R)$ 个半径 $1/p$、中心偏移 $j/p$ 的区间盖住，$\omega(c-j/p)\lesssim(1+R)^{2m_0}\omega(c)$，再用截断线性函数的次可加性即可。这里 $p\ge2$，并可增大 $R$ 至至少一。取 $\epsilon$ 为 $A^{-1}+F_p(d)$ 的充分小固定正幂，右端过大时直接用波的范数。于是有某个 $\eta_0>0$ 使
$$
       \|R_x\widetilde w\|_{(2)}
                \le C_{x,\psi}\big(A^{-\eta_0}+F_p(d)^{\eta_0}\big).
                                                                    \tag{5}
$$

## 去掉纵向权

单壳稿 (2) 的证明对 $\mathbf1_I$ 换成 $(1+b)^{-1}$ 仍成立，因与 $a$ 交换，原证明所有只在投影后使用的误差都已经在该权下控制。所用单壳稿中对中心 $c$ 的常数至多为 $C(1+|c|)^n$，其中 $n$ 固定，可以先选足够大的 $m_0$。说明一致性如下。公式 (3) 的 $C(f)$ 只付至多一次中心幂。各扩楔的局部交换用平移图界时，可先将整片涂抹平移回横坐标零，能量图常数不变，且推进不动横坐标。微分 $N$ 后只有一次 $y$。固定半径的去均值亦可随 $c$ 平移，$l_f$ 仅增加一次中心幂。故上述幂控制成立，未要求 $c$ 与 $A$ 有大小关系。

对 $x_1=(1+b)x$ 再用一次单壳稿及 (5)。这是同一侧的允许测试，原测试作平移导数后推进 Gaussian 仅多实指数权。又
$$
        [b,T_f]=-H_{f'},\qquad
        \|H_{f'}x\|\le C_x\|f'\|_2\lesssim\sqrt p .
$$
第一式用 $[N,b]=ik$、$[k,H_f]=-iH_{f'}$，可在群光滑槽上按分布读。第二式用 $(G_{f'})^*G_{f'}\le G_{|f'|^2}$ 和完整位置外变量的 Sobolev 上盖，见 08 壳稿 (4)。把 $x$ 换成 $x_1$ 后，$F_p(d)$ 至多变为 $C_x F_p(d)^{1/2}$，由 $b$ 与剖面强对易、$x$ 有二阶 $b$ 矩和 Cauchy。用
$$
        T_f x=(1+b)^{-1}\big(T_f x_1-H_{f'} x\big)
$$
便得 (1)，允许减小 $\eta$。

最后 $a\le 2p^2$ 的整段按单壳稿及上述去权取 $O(p)$。$p^2\le a\le A$ 用 (1) 按二幂求平方和，幂误差可和。$A<a\lesssim p^6$ 用同页 (1) 的粗上盖 $O(p)$ 加几何权。更高的 $a\asymp T$ 用单壳稿 (3) 所给粗界 $C T^{1/4}\sqrt p$，去权同样成立，平方和至多 $C A p/p^3\le C p^2$，因 $A\le p^4$。故 (2) 成立。

**范围。** 对 $d\ll1$，若只用 $F_p(t)\le C\min(1,1/t)$，(2) 中仍可出现 $O(\log(1/d))$ 的代价。尚未由本页的定量逼近得到 $d=p^{-\epsilon}$ 时的无条件有界和。
