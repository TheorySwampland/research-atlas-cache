# 标记位置奇差的强极限和能量阶

使用[位置配对](motion.md)、[谱带](band.md)、[远参考 (4)](reference.md)、[单环抵消 (1)](odd.md)和 07 [强入口 (2)][entry]。以下为这些候选输入下的推导。对实际面窗 $f$，令
$$
 \begin{aligned}
   C_i(t,f)(y)&=\frac1t\int(y_i-x_i) f(x) B_t^x(y)\,d^2x,\\
   B_t^x&=D u_{X(x,t)},\qquad q(dy)=M_1(dy).
 \end{aligned}
$$
$K$ 是标记生成元，$S_h=\exp(-hK)$。$g$ 为磁二点平方根。这里要处理的是两个远近方向都无截断的位置权。可先取 $f$ 光滑紧支。

## 结论

对 $i=1,2$，任意 $h>0$ 有向量
$$
     C_{i,h}(f)
        =2\sum_{d\in 2^{\mathbb Z}} S_h
            \int_{d\le |x-y|<2d}(y_i-x_i)
                                  f(x) k(x,y)q(dx).               \tag{1}
$$
逐档先在同一面记录中对 $x$ 积分，得到标记向量再用 $S_h$。级数在 $\mathscr E=L^2(\pi M)$ 中绝对收敛，有
$$
 \boxed{\qquad
        S_h C_i(t,f)\ \longrightarrow\ C_{i,h}(f)
                                    \quad\text{于 }\mathscr E ,
       \qquad
        \|C_{i,h}(f)\|\le C\sqrt h\, g(h)\|f\|_2 .
 \qquad}                                                           \tag{2}
$$
这里 $t\downarrow0$。对 $0<t\le h$，同一上界也给 $S_h C_i(t,f)$ 及 $\mathbf1_{[0,1/h]}(K) C_i(t,f)$。从而在每个 $\lambda\ge1$ 上，
$$
  \|\mathbf1_{[0,\lambda]}(K) C_i(t,f)\|
                \le C \lambda^{-1/2}g(1/\lambda)\|f\|_2             \tag{3}
$$
一致于所有 $t>0$。$f$ 可按面积二次范数闭包传递。还存在 $C_i(0,f)$ 使 $C_i(t,f)$ 在范数 $\|(1+K)^{-\delta}\cdot\|$ 下强收敛至它，对任意 $\delta>\beta-1/2$ 成立。这一极限的正时间版本恰为 (1)。尤其它是真面联合型的连续对偶向量。没有声称 $C_i(0,f)$ 在原二次空间中。

## 单档的严格小幂

先取 $g(1)=1$。记 $F_t$ 为[单环稿](odd.md)的单位档，$0<t\le1$。在[多层比较 (4)](reference.md)中取 $T\ge1$，得
$$
  \|\mathbf1_{[0,1/T]}(K)F_t(f)\|
       \le C\,t\,T^{-1/2}
          \left[1+\sum_{1\le L\le T\ {\rm 二幂}} L g(L)L^{-\eta}\right]
                      \|f\|_2
       \le C\, t\sqrt T g(T)T^{-\eta}\|f\|_2 .
$$
后一式先将 $\eta$ 缩到 $0<\eta<1-\beta$，再用滑动幂求和。取 $C_i(t,f)$ 中 $d\le|x-y|<2d$ 的档为 $C_i^d(t,f)$。用 $d$ 作长度一，磁单位换成 $X(d\,\cdot)/g(d)$，在归一后使用上式，得到
$$
 \begin{split}
  \|\mathbf1_{[0,1/h]}(K) C_i^d(t,f)\|
         &\le C\sqrt h\,g(h)(d/h)^\eta \|f\|_2
                                        &&(t\le d\le h),\\
  \|C_i^d(t,f)\|&\le C\sqrt d\,g(d)\|f\|_2 &&(d\ge t).
 \end{split}                                                       \tag{4}
$$
确切地，磁窗换为 $f_d(x)=d^2 f(d\,x)$，二次范数变为 $d\|f\|_2$。位置差给 $d$，梯度给 $d^{-1/2}$，磁单位给 $g(d)$，再除以 $t$。在上式代入 $T=h/d$、高度 $t/d$、$g_d(T)=g(h)/g(d)$ 即得首项。第二项亦由[位置损失 (6) 的分档上盖](../generator/loss.md)直接给出。对小于最小二幂档的中心圆盘，用 $d=t$、高度一的中心版。若中心断点在 $t$ 与 $2t$ 之间，仍满足该版的奇权条件。

对 $S_h$ 也有 (4) 第一行。将正谱分为 $[0,1/h]$ 及 $[2^j/h,2^{j+1}/h]$，各档付 $e^{-2^j}$。当 $h/2^{j+1}\ge d$ 用第一行，否则用第二行，换元只付 $2^j$ 的固定幂。对 $d\le h$ 用第一行求和，对 $d>h$ 用第二行求和，因 $\alpha>1/2$ 而绝对收敛。这说明 (2) 中的估计，且与直接绝对值上盖相比，近端没有档数损失。$t>h$ 时总范数至多 $C\sqrt t\,g(t)\|f\|_2\le C'\sqrt h\,g(h)\|f\|_2$，得到 (3)。

## 每档的极限

固定 $d$，在这一档先把权写成有限个分离位置权的乘积。由[强入口 (2)][entry]，$C_i^d(t,f)$ 趋于 (1) 中对应的 $2\int (y_i-x_i)f(x)k(x,y)q(dx)$。这里所用的是 $\pi M$ 下的二次收敛。说明从 $\pi$ 下的极限转接。两位置支撑在互离紧片，在 $y$ 端取固定的当地参考。按[单环预备界 (2)](odd.md)的证明，各片上除去当地参考后的上确界在任意固定有限阶有界，局部 $M$ 质量也有相同矩界。故可乘回 $M$ 并传二次极限。

权连续时作一致逼近；圆环的边缘可用宽 $\epsilon$ 的稍大环带控制。确实对固定 $y$，加权的 $x$ 端平均可用该局部一次标记及面积二次范数控制。为允许 $M(dy)$ 与窄带相关，把 $y$ 片再分成直径至多 $\epsilon$ 的格片，各自把 $x$ 的带换成绕格片中心稍宽的确定带。直接用 Hölder，若 $m_j$ 为这些片的 $M$ 质量，$V_j$ 为相应带的上盖，则
$$
 E\sum m_j V_j^2\le
       \|M(\text{紧片})\|_2\,
             \left(\sum_j E V_j^{2p}\right)^{1/p},
                       \qquad p\ge2 .
$$
格片数为 $O_d(\epsilon^{-2})$，$\|V_j\|_{2p}\le C_{p,d,f}\sqrt\epsilon$，取 $p>2$ 即足够。也可用光滑径向二幂分割从头到尾替换尖锐档。于是固定档的结论成立。先取有限档传极限，利用 (4) 在两端的一致几何尾即得 (1)–(2)。

对 (3) 按 $\lambda=2^j$ 用滑动幂，右边至多 $C2^{j(\beta-1/2)}\|f\|_2$。在有界谱段上对 $S_h$ 的极限乘有界逆算子即可，按此上盖求和给所述负范数收敛。记 $C_{i,0}=C_i(0,\cdot)$。

## 恢复伸缩修正的一份正交分量

置 $\mathcal Z_i(f)=(1-\Pi) C_i(0,f)$。由[位置损失 (1)–(4)](../generator/loss.md)，
$$
  \Pi C_i(0,f)=D A^{-1}\partial_i\xi(f),\qquad
                 \frac1t Z_i u_t(f)\longrightarrow\mathcal Z_i(f).
                                                                    \tag{5}
$$
前式按磁谱理解，范数平方至多 $\langle \xi(f),|p|\xi(f)\rangle$。后式在上述负范数中成立。在 $f$ 为光滑紧支实窗时，记
$$
     V_0(f)=(1-|p|^2/(2A^2))\xi(f)
$$
取物理磁谱表示，$V(f)$ 是[逐槽修正](../generator/velocity.md)。对任意正高度有界紧支读数的预测 $v$，
$$
     \boxed{\quad
        \sum_{i=1}^2\langle\mathcal Z_i(f),Z_i v\rangle
                            =2\langle V(f)-V_0(f),v\rangle .
     \quad}                                                        \tag{6}
$$
确实 $Z_i v$ 由[位置配对](motion.md)中截断坐标的证明属于标记型域，可在 (5) 取 $\delta=1/2$。将左边先写成正高度配对 $\sum_i\langle Z_i u_t(f),Z_i v\rangle/t$，这等于 $\langle W u_t(f)/t,v\rangle$。这里 $W$ 是位置损失稿的算子，不是热浴校正乘子。该配对只需 $v$ 的 $Y_i Dv$ 平方可积，用相同截断及位置稿的一次位置算子对称性即可。由该稿 (4) 的强极限得 (6)。

因此每枚非零光滑紧支实窗 $f$ 都满足
$$
                       \sum_i\|S_h\mathcal Z_i(f)\|^2>0
                                     \qquad(h>0).
$$
若为零，谱演算及 (6) 使 $V(f)=V_0(f)$，违背[强源严格性 (2)](../generator/virial.md)。这里用正高度有界读数的预测在 $L^2(\pi)$ 中全张成，见[单面重构][one]。即使在有尺度律的情形，$V_0$ 的质量谱乘子也不该直接当作场维数。这一正交余量本身尚未得到选择符号。

[entry]: ../../20261211-ising-c4-07-radial-comparison/shell/entrance.md
[one]: ../../20261211-tangent-uniqueness/fk/single.md
