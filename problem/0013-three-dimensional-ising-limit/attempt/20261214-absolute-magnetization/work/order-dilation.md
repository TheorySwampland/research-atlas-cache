# 非负有界变差窗在原格上的双边伸缩率

在[题定模型](../../../problem.md)上，$L(V)$ 用[一份高斯噪声](noise.md#用一份独立高斯变量定标)定单位。记 $Q=[0,1)^3$，$G(z)=E\sigma_0\sigma_z$。给定 $M\ge1$，取非负有界变差函数 $f$，满足
$$
 \operatorname{supp} f\subset[-M,M]^3,\qquad
 \|f\|_\infty+\sum_{i=1}^3 |D_i f|(\mathbb R^3)\le M,\qquad \int f\ge M^{-1}.
$$
格胞积分把没有点值的窗也放在同一原格上。记
$$
 U_R(f)=\sum_{z\in\mathbb Z^3}\sigma_z\int_{(z+Q)/R} f(x)\,dx,\qquad
 \ell_R(f)=L(U_R(f)).
$$

**结论**　存在 $R_M<\infty$、$c_M>0$，对所有上述窗和全部实数 $S\ge R\ge R_M$，
$$
 \boxed{\quad
 (S/R)^{-5/2}\ \le\ \frac{\ell_S(f)}{\ell_R(f)}
                  \ \le\ (S/R)^{-c_M}.\quad}                    \tag{1}
$$
所以不除体积的读数 $L(R^3U_R(f))$ 在两宽之间的增长因子介于 $(S/R)^{1/2}$ 和 $(S/R)^{3-c_M}$。对数读数关于对数半径为 Lipschitz 函数，几乎处处的斜率在相同区间。这个结论不要求窗为径向、凸集或连通集。对[等权格胞并](order.md#边长判据)，在各自对格的整数宽度上，未除体积恰为每站权重一的原始和。对光滑窗通常使用的点采样，末节另给同样的斜率界。

用到的格点输入为[插层凸序](order.md#原格上可证明的跨尺度序)、[单窗与增量估计 (1)–(3)](order-quantitative.md#非负增量)及[频率稿的 Fourier estimates 一节](../../20261211-critical-magnetic-path/paper/scale.tex)。具体只用 $G$ 逐坐标关于绝对值非增，MMS 轴向比较，谱密度在主频胞内逐绝对坐标非增，以及 $\chi_{bR}/\chi_R\le Cb^2$、$\chi_R\ge cR$，其中 $\chi_R=\sum_{|z|_\infty\le R}G(z)$，$b,R\ge1$。不用该稿的严格指数改进。

## 两个辅助核

以下均在格点长度单位下。对 $|z|_\infty\le CR$，由 MMS、行和及固定倍数比较有
$$
 G(z)\le \min(1,C'\chi_R/(1+|z|)^3).
$$
在任一坐标面上求和，半径 $\chi_R^{1/3}$ 内用一，外面用衰减项，得 $O_C(\chi_R^{2/3})$。因逐坐标单调，对单步差取绝对值后沿轴求和，只需两倍过原点平面和。故
$$
 \sum_{|z|_\infty\le CR}|G(z+p)-G(z)|
      \le C'(1+|p|)^3\chi_R^{2/3}\qquad (p\in\mathbb Z^3).         \tag{2}
$$
这里按坐标逐步移动，用到的更大半径至多为 $CR+|p|+1$，幂三足以吸收滑动上界。

一核 $K_1$ 为 $G$ 的三线性插值。另一核 $K_2$ 的连续 Fourier 变换是 $\psi g$，$g$ 为格协方差谱密度，$\psi$ 为支在 $(-\pi,\pi)^3$ 的固定非负光滑窗，关于各坐标偶且随绝对值非增，$\psi(0)=1$。频胞以外取零，采用逆变换系数 $(2\pi)^{-3}$。对两核均有
$$
 \sup_{|x|_\infty\le CR}\int_{|y|_\infty\le CR}
   |K_i(x-y)-G(\lfloor x\rfloor-\lfloor y\rfloor)|\,dy
    \le C''\chi_R^{2/3}.                                         \tag{3}
$$
第一核只用 (2) 的有限偏移。对第二核写 $K_2(v)=\sum_p\check\psi(v-p)G(p)$，$\check\psi$ 是 $\psi$ 的连续逆变换。周期化 $\sum_p\check\psi(v-p)$ 的 Fourier 系数为 $\psi(2\pi k)$，故恰为一。令 $z=\lfloor x\rfloor-\lfloor y\rfloor$，把每项写成 $\check\psi(v-p)[G(p)-G(z)]$，再对 $p-z$ 求和。系数随 $|p-z|$ 快降，(2) 即足。

## 保质量伸缩的二阶损失

写 $F(x)=f(x/R)$，$F_t(x)=t^{-3}F(x/t)$，先取 $1\le t\le2$，$d=t-1$。令
$$
 V(H)=\sum_z\sigma_z\int_{z+Q} H,\qquad
 q(H)=E V(H)^2,\qquad q_t=q(F_t).
$$
由[有限表比较 (6)](order-quantitative.md#匹配边长的稳定性)有 $q_t\asymp_M R^3\chi_R$。同时
$$
 \|F_t-F\|_1\le C_M d R^3 .
$$
对光滑窗沿伸缩路径积分，用 $\|F\|_1=O_M(R^3)$、$\sum |D_i F|=O_M(R^2)$ 和支撑半径 $O_M(R)$。一般窗可先平滑再送极限。令 $q^{(i)}$ 为对应于 $K_i$ 的连续二次型。由 (3) 和双线性分解，
$$
 \begin{aligned}
 |q(F)-q^{(i)}(F)|&\le C_M R^3\chi_R^{2/3},\\
 |(q_t-q_1)-(q^{(i)}(F_t)-q^{(i)}(F))|&\le C_M d R^3\chi_R^{2/3}.
 \end{aligned}                                                    \tag{4}
$$
第二式保留了步长，故也能处理 $S=R+1$ 或更小的移动。

第二核在频域逐绝对坐标非增。连续 Fourier 换元即得 $q^{(2)}(F_t)\ge t^{-3}q^{(2)}(F)$。配合 (4)，得到
$$
            q_t/q_1\ge t^{-3}-C_M d\chi_R^{-1/3}.                 \tag{5}
$$

第一核在空间逐绝对坐标非增。置 $D(v)=-v\cdot\nabla K_1(v)\ge0$，取几乎处处的导数。记 $J(r)=\int_{[-r,r]^3}K_1(v)\,dv$，由插值和固定倍数比较，$J(r)\asymp\chi_r$ 对 $r\ge2$ 成立。取足够大的固定 $b>1$，使 $r\ge2b$ 时 $b^{-3}J(r)\le J(r/b)/2$，这里用到滑动上界的次数二小于三。于是
$$
 \begin{aligned}
 c_b\chi_r
 &\le J(r/b)-b^{-3}J(r)\\
 &=\int_1^b s^{-4}\int_{[-sr/b,sr/b]^3}D(v)\,dv\,ds
 \le \tfrac13\int_{[-r,r]^3}D(v)\,dv .
 \end{aligned}                                                    \tag{6}
$$
另一方面 $W(u)=\int F(x)F(x+u)\,dx$ 在 $|u|_\infty\le c_M R$ 时至少为 $c'_M R^3$。这是 $W(0)$ 的 Cauchy 下界和 $|W(u)-W(0)|\le C_M R^2|u|$。由换元与 (6)，
$$
 -\frac{d}{d\log t}q^{(1)}(F_t)=\int W(u)D(tu)\,du\ \ge c''_M R^3\chi_R .
$$
导数等式可先按 $t$ 积分，$K_1$ 局部 Lipschitz，$W$ 有紧支撑，故用 Fubini 即可。用 (4) 吸收误差，得
$$
        c_M d\le 1-q_t/q_1\le C_M d .                            \tag{7}
$$

## 格胞常值起点

若 $F$ 在单位格胞内常值，令 $V_t=V(F_t)$、$s_t=L(V_t)$。由[插层序的共同格胞位移](order.md#原格上可证明的跨尺度序)，$V_t\le_{\rm cx} V_1$。故
$$
 P_t(u)=E(V_1-u)_+-E(V_t-u)_+\ge0,\qquad
 \int P_t=\frac{q_1-q_t}2,\qquad
 \int u^2P_t=\frac{E V_1^4-E V_t^4}{12}.                           \tag{8}
$$
最后一项为 $O_M(dq_1^2)$。逐项展开四重和之差，取绝对值，一槽为权差，其 $\ell^1$ 范数至多为 $C_M dR^3$。其余槽权一致有界且有支撑。每种 Wick 配对中差槽的另一端按行至多付 $C_M\chi_R$，余下一对至多付 $C_M R^3\chi_R$。

设 $c_0=\sqrt{2/\pi}$，$G_*$ 为独立标准高斯。定标方程在 $s=s_1$ 处两侧的比较量为
$$
 E|V_1+s_1G_*|-E|V_t+s_1G_*|
    =\frac{c_0}{s_1}\int e^{-u^2/(2s_1^2)}P_t(u)\,du .             \tag{9}
$$
由 (7)、(8) 和 $s_1^2\asymp q_1$，对 $P_t$ 除自身质量后用 Jensen，右边至少为 $c_M d s_1$。方程的斜率绝对值至多为 $\sqrt2\,c_0$，故 $s_t/s_1\le1-c_M d$。

为证明另一方向，需要常数小于三的对数斜率。记 $a=q_t/q_1$。当 $a\ge10/13$ 时，对 $s_t\le s\le s_1$ 有 $q_t/s^2\ge (10/13)(7/8)=35/52$。由[有限表稿 (2)、(3) 后的 Jensen 界](order-quantitative.md#非负增量)，
$$
 \sqrt2-Ee^{-V_t^2/(2s^2)}
 \ge\sqrt2-1+(1-e^{-105/104})/3>5/8 .
$$
左端乘 $c_0$ 为方程斜率绝对值。用 (9) 中指数至多为一及 $q_1/s_1^2<26/25$，
$$
 1-s_t/s_1\le\frac{104}{125}(1-a)
 \le\frac{104}{125}(1-t^{-3})+O_M(d\chi_R^{-1/3}).
$$
由于 $1-t^{-5/2}\ge(5/6)(1-t^{-3})$ 且 $104/125<5/6$，留下至少为常数乘 $d$ 的严格余量。

若 $a<10/13$，则 $t\ge(13/10)^{1/3}-O_M(\chi_R^{-1/3})$。由同一有限表稿的 (2) 及本稿 (5)，
$$
 s_t/s_1\ge \sqrt{175/208}\ t^{-3/2}(1-O_M(d\chi_R^{-1/3})).
$$
因 $(13/10)^{1/3}\sqrt{175/208}>1$，同样有严格余量。合并得到在充分大的所有 $R$ 上
$$
         t^{-5/2}+c d\le s_t/s_1\le1-c_M d.                      \tag{10}
$$
常数 $c>0$ 可取绝对常数，起算半径允许依赖 $M$。

## 镜面不等式与任意对格位置

设 $p,p'$ 是相邻站，$w$ 为非负有界有限表，$S(w)=\sum_iw_i\sigma_i$。对任意实 $1$-Lipschitz 函数 $\phi$，
$$
 \left|E\big[(\sigma_p-\sigma_{p'})\phi(S(w))\big]\right|
   \le\sum_i w_i |G(p-i)-G(p'-i)| .                              \tag{11}
$$
在过边中点的坐标镜上折叠。先取镜像对称有限自由盒，$\theta$ 表示镜像，$i$ 在 $p$ 一侧。设 $D_i=(\sigma_i-\sigma_{\theta i})/2$，$C_i=(\sigma_i+\sigma_{\theta i})/2$。给定全部 $C_i$，非零的 $D_i$ 构成其诱导图上的零场双强度铁磁系统，跨镜边只贡献依赖同异号标签的常数。取此图的 FK 边，簇符号为独立公平符号。若 $D_p\ne0$，固定其簇之外的所有符号，则 $S(w)$ 对该簇符号的系数为 $\sum_{i\leftrightarrow p}(w_i-w_{\theta i})$，故绝对值估计至多付两倍此系数的绝对值。若 $D_p=0$，原项已为零。两个站同属此反号簇的无条件概率为
$$
 E[D_pD_i]=\tfrac12[G(p-i)-G(p'-i)]
$$
在有限盒中右边用相应两点期待，等式仅用反射对称。于是逐项上盖并自由耗尽得 (11)。

令 $P(w)=L(S(w))^2$。由[定标隐微分](order-quantitative.md#非负增量)，在非零权处
$$
 (\partial_{w_p}-\partial_{w_{p'}})P(w)=
 \frac{2L(S(w)) E[(\sigma_p-\sigma_{p'})J'(S(w)/L(S(w)))]}
      {\sqrt2-Ee^{-S(w)^2/(2L(S(w))^2)}} ,
 \qquad J(x)=E|x+G_*|/c_0 .
$$
$J'$ 是 $1$-Lipschitz。若权有界，支撑与所比较站都在半径 $O_M(R)$ 内，由 (11)、(2)，
$$
       |(\partial_{w_p}-\partial_{w_{p'}})P(w)|\le C_M\chi_R^{2/3}.\tag{12}
$$
这允许以每单位搬运距离 $\chi_R^{2/3}$ 的代价比较两份空间权。

令 $F^\circ$ 为 $F$ 在各单位格胞内的平均值。其总变差仍至多为 $MR^2$，因第 $i$ 方向跳跃的绝对值之和至多为 $\int|F(x+e_i)-F(x)|dx$。若支撑略为外扩，只需将 (10) 中参数 $M$ 改为某个固定更大常数。$F$ 与 $F^\circ$ 在 $t=1$ 给出完全相同的格点权。证明
$$
 |L(V(F_t))^2-L(V((F^\circ)_t))^2|
       \le C_M d R^3\chi_R^{2/3}.                                \tag{13}
$$
对两份终点格权取线性插值，每条权非负、总质量相同、单站一致有界。把 $P$ 关于权的梯度记作 $a_z$。在这条插值上，待积分的方向导数为
$$
 \sum_{z\in\mathbb Z^3}\int_{z+Q}\big(F(x)-F^\circ(x)\big)
                      [a_{\lfloor tx\rfloor}-a_{p_z}]\,dx,
$$
其中 $p_z$ 可逐胞任取，因为胞内差积分为零。若 $dR$ 大于一个固定小常数，取 $p_z=\lfloor tz\rfloor$，与 $\lfloor tx\rfloor$ 相距至多六个格步。由 (12) 与 $\|F-F^\circ\|_1\le C_M R^2$ 即得 (13)。后一个不等式由逐坐标作胞内均值、逐次用一维积分变差界得到。

若 $dR$ 充分小，则取 $p_z=z$。只有厚度 $C_M dR$ 的胞内边带有贡献，且相距格步数有绝对上界。所有这些带上的 $\int|F-F^\circ|$ 总和至多为 $C_M dR\cdot R^2$。确实对每个坐标上的每一根单位纤维，$|F-F^\circ|$ 的本质上确界至多为它在纤维上的积分加纤维内总变差。乘边带厚度后按横向积分，逐轴相加即得。也可先对光滑 $F$ 证明后取一致总变差的磨光近似。再用 (12) 即得 (13)。

除以 $L(V(F))^2\asymp_M R^3\chi_R$，(13) 给出的相对误差为 $O_M(d\chi_R^{-1/3})$。转回一次方时两端均可比。故 (10) 中上下两份正余量吸收误差，得到 (1) 在 $1\le S/R\le2$ 时的结论。任意更大倍率分成有限段，按每一段起点重新作格胞平均即可。

## 光滑点采样及限制

固定非零非负紧支光滑窗 $f$，令 $\ell_R^{\rm pt}=L(R^{-3}\sum_z f(z/R)\sigma_z)$。有
$$
       c_f\le-\partial_{\log R}\log\ell_R^{\rm pt}\le5/2
$$
对所有充分大的实数 $R$ 成立。确实，(10) 与 (13) 给格胞积分版在 $t=1$ 右侧留出严格余量，所以其负对数斜率与 $0,5/2$ 均有正距离。把格胞平均换成点采样后，原窗及其对数导数窗 $-(3+x\cdot\nabla)f$ 分别只差支撑一致、上确界为 $O_f(R^{-1})$ 的权密度，二范数误差为原磁单位的 $O_f(R^{-1})$。定标函数 Lipschitz，且
$$
 \partial_{\log R}\log L(V)=
 \frac{E[J'(V/L(V))\ \partial_{\log R} V/L(V)]}
      {\sqrt2-Ee^{-V^2/(2L(V)^2)}}
$$
的分母有绝对正下界，$J'$ 和 $u\mapsto e^{-u^2/2}$ 都是有界 Lipschitz 函数。故斜率只改动 $O_f(R^{-1})$。这里没有对不光滑指标在非整格宽度的点采样声称可微性。

(1) 给每个窗自己的保质量严格收缩和不除体积时的严格增长。它控制了逆定标的误差，仍未控制两枚不同窗在无限多个尺度段上**相对**增速的带号累积，不能据此推出 C。
