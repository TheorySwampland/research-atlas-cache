# 配平记录的正交补全

**有限表结论**　从一条平衡两侧响应的记录，补出端点律下两层各自的布朗观测。只须一次条件有序耦合。给定信号时，两层的仪器噪声相互独立。任意时间段的共同位移恰有[式 (4)](#同一耦合在任意时间段上的共同位移)的表达。这个有限表论证不需要三维输入。

## 允许重复的坐标

令 $X_i,Y_i$ 是两个独立零场铁磁 Ising 模型中指定的自旋乘正系数，$i=1,\ldots,N$。每层内部允许不同坐标使用同一站，系数可不相等。实际全格有限边际也可以使用。取
$$
 F=\sum_i(c_i X_i+d_i Y_i),\qquad c_i,d_i>0,\qquad
 h=E F_+=E F_-,\qquad dP^\pm=F_\pm dP/h .
$$
如[终端稿](terminal.md)，$\|dP^\pm/dP\|_2\le\sqrt6$。在先验 $P$ 下，令
$$
 \begin{aligned}
 dZ_i&=(p_i X_i-q_i Y_i)\,dt+dW_i,\\
 a_i&=E_t(F X_i),\quad b_i=E_t(F Y_i),\quad H_i=\sqrt{a_i^2+b_i^2},\\
 p_i&=b_i/H_i,\qquad q_i=a_i/H_i .
 \end{aligned}                                                    \tag{1}
$$
这里 $E_t$ 只给出 $Z$ 的历史。$X_i^2,Y_i^2$ 仍然确定，后验仅新增实场和非负的 $X_iY_i$ 键。重复的站只须将所有入射项相加。因此终端稿的无爆破解、$E_t F=0$、正鞅 $a_i,b_i$ 及 (7)–(9) 仍成立。下面仅用有限时间 $T$。无需把重复坐标时的终端支撑写成直积。

## 补出两份完整记录

另取一组独立标准布朗运动 $W'_i$，定义
$$
 \begin{aligned}
 dK_i&=(q_i X_i+p_i Y_i)\,dt+dW'_i,\\
 dR_i^X&=p_i\,dZ_i+q_i\,dK_i,\\
 dR_i^Y&=-q_i\,dZ_i+p_i\,dK_i .
 \end{aligned}                                                    \tag{2}
$$
给定原表，代入 (1) 后，后两行的漂移分别为 $X_i,Y_i$，噪声是 $(W,W')$ 的可预测正交变换。它的全括号是 $t I_{2N}$，故为标准布朗运动。因这个条件律不依赖原表，整套噪声独立于原表。用 $F_\pm/h$ 改变原表分布后结论不变。这一点保证输出的两层报告在每端都恰是普通的**独立加噪**。两层信号本身按 $P^\pm$ 相关。

现在耦合两个端点。先按两端共同的记录律抽取 $Z|_{[0,T]}$。该记录律的密度是 $h_T/h$，$h_T=E_T F_+=E_T F_-$。给出记录后，按两端各自的后验做任一有序耦合，如[终端稿 (6) 前](terminal.md)。再给两端使用同一个 $W'$，独立于所有已抽取的量。由此两端各自的联合律恰为 (1)–(2) 在相应定权后的律。这里的随机积分可取在原试验中定义的同一可测版本，两端对该试验绝对连续。没有声称 $Z$ 在知道耦合的两份表后仍有原来的布朗分解。

## 同一耦合在任意时间段上的共同位移

写 $\Delta$ 为上端减下端。两端有同一 $p_i,q_i$，故几乎必然
$$
 \binom{d\Delta R_i^X}{d\Delta R_i^Y}
    =\binom{q_i}{p_i}(q_i\Delta X_i+p_i\Delta Y_i)\,dt\ge0.     \tag{3}
$$
这表示两条差路径从零开始且各自非减。给定记录的条件位移均值为 $a_i(T)/h_T,b_i(T)/h_T$。将它们乘记录密度并用鞅性倒推到 $t\le T$，得
$$
 E_{\rm coupling}\big[\min(p_i,q_i)(q_i\Delta X_i+p_i\Delta Y_i)\big]
       =\frac1h E\min(a_i(t),b_i(t)).
$$
左式中系数取时刻 $t$，右式的期望按先验试验计算。更一般地，给左式乘任一有界非负 $Z$ 的 $t$ 时刻可测权，右式也乘同一权。因而对非负确定性权 $w_i$ 和任意 $0\le l<T$ 有
$$
 \boxed{\quad
 E_{\rm coupling}\sum_i w_i\int_l^T
       \min\left(\frac{d\Delta R_i^X}{dt},\frac{d\Delta R_i^Y}{dt}\right)dt
      =\frac1h\sum_i w_i\int_l^T E\min(a_i(t),b_i(t))\,dt .
 \quad}                                                            \tag{4}
$$
用每层的时间平均作输出，例如 $\widehat X_i=(R_i^X(T)-R_i^X(l))/(T-l)$，则每端给定原表的输出是原信号加独立方差 $1/(T-l)$ 的高斯噪声。由 (3) 与取小者的凹性，
$$
 E_{\rm coupling}\sum_i w_i \min(\Delta\widehat X_i,\Delta\widehat Y_i)
    \ \ge\ \frac{1}{h(T-l)}\sum_i w_i\int_l^T E\min(a_i(t),b_i(t))\,dt
    \ \ge\ \frac1h\sum_i w_i E\min(a_i(T),b_i(T)).               \tag{5}
$$
末步用最小值是超鞅。即使 $T$ 很小，此式也没有额外的 $T$ 因子。与[原自旋有限时间稿 (4)](finite.md)的对象有区别，(5) 只比较带噪输出。

还有一个直接的输运上盖。令 $\mathcal W$ 是两端 $\widehat X-\widehat Y$ 的普通一阶输运距离，费用为 $\sum w_i|z_i-z_i'|$。写 $A=\sum_i w_i(a_i(0)+b_i(0))$。由 (3) 的非负性，原位移和的均值为 $A/h$，故
$$
 \boxed{\qquad
 1-\frac{h\mathcal W}{A}\ \ge    \frac{2}{A(T-l)}\sum_i w_i\int_l^T E\min(a_i(t),b_i(t))\,dt .
 \qquad}                                                          \tag{6}
$$
没有假设所构造的耦合达到输运最优。

## 条件表的精度矩阵

在给定 $Z$ 后，设
$$
 P_i=\int_0^T p_i^2\,dt,\quad Q_i=\int_0^T q_i^2\,dt,\quad
 J_i=\int_0^T p_iq_i\,dt,\qquad
 B_i=\begin{pmatrix}Q_i&J_i\\J_i&P_i\end{pmatrix}.
$$
则未定权试验中，$R_i(T)=(R_i^X(T),R_i^Y(T))$ 给定表与 $Z$ 的条件律是
$$
 R_i(T)=\binom{\int p_i\,dZ_i}{-\int q_i\,dZ_i}
                           + B_i\binom{X_i}{Y_i}+\xi_i,\qquad
 \xi_i\sim N(0,B_i) .                                              \tag{7}
$$
右侧噪声条件独立，$B_i$ 允许退化。两端定权后同样成立。反过来知道所有 $R(T)$ 再给出 $Z$ 时，原表后验只有各自的实场，因而在未定权试验里两层条件独立。具体地，把给出 $Z$ 后的密度乘 (7) 的似然，后者在每个坐标产生混合项 $-J_i X_iY_i$，恰好消去前者的竖键。其它非常数项加总成 $\sum_i R_i^X(T)X_i+R_i^Y(T)Y_i$。退化矩阵可直接在像空间上求似然。因此给出 $R(T)$ 后的后验不再依赖 $Z$。

[在任意两格上的应用](window.md)使用 (5)，直接取同一原站对应多枚细坐标。
