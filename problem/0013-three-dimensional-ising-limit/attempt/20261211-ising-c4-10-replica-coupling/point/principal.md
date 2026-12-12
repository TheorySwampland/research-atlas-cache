# 零横频处的主值强制实性

ising-max-10，Lacia。使用[应力通道 (1)–(5)](stress.md)的记号和全部候选前提。再用[角矩阵 (2) 的证明](algebra.md)（6405fae4）、[零位置 (1)–(2) 的证明](circuit.md)（cceff72c）中实局域行的全光线读数、奇标量扇区无零位置质量。中心截断与应力、Poincaré、真实位置和物理共轭对易。下文不要求它在 $Y$ 中取常值或保持 $Y$。

## 结论

对可比较的同一列 $a$，即[应力通道 (1)](stress.md)满足该稿的单场等式，若另有 $KCa=a$，则
$$
                     \boxed{\qquad Ca=a .\qquad}                    \tag{1}
$$
特别这里用一枚自局域场的两个相同输入，不要求它与真实应力的交换子具有因果支撑。两个实轴边值的主值系数来自 $a^\top K^{-1}a$ 和 $a^\top a$。本页的关键是前者用的是正定内积，后者是双线性配对。

## 先令横频趋零

写 $t=-v^2$，$v>0$。按[应力通道 (4)](stress.md)，总动量 $k$ 在 $n\cdot k=0$ 面时，$B$ 正是 $T_{nn}$ 分量除以 $(n\cdot p)^2$。其它三个张量收缩均为零。令 $Z$ 为能量图常数有界的一枚中心指标。用 $Z$ 压住三点函数及[应力通道 (2)](stress.md)，$B$ 保留原符号。$U_Z(v)$ 是 $Z\mu(e^{ivw})$ 在 $L^2(dm;Y)$ 上的压缩，$w$ 为实际内部位置。横反射使两种 $v$ 符号得到同一压缩。

对一个非零实多项式 $P$，置
$$
    W_y(n)=n^j P(\partial_y)
            \frac{(n/e^y)^D T_0^{-1}a}{n^2+e^{2y}},
       \qquad
    f_\varphi(m)=m^{j-2}\varphi(\log m).
$$
可取 $P$ 使 $W_y$ 是普通质量二次波，且有共同非零常数 $c_0$，
$$
 \int \varphi(x) P(\partial_y)B(-v^2;x,y)\,dx
             =c_0\langle C W_y,U_Z(v)(f_\varphi a)\rangle .        \tag{2}
$$
说明密度和减项。保持 $n\cdot p=b>0$，另以 $n$ 兼记积分中的正质量哑变量，以下质量写成 $n'$。统一基准为 $d^3p$。外真空槽用 $db\,dp_{\rm tr}\,dm/b=d^3p/m$，除去 $m^D$ 后还剩 $m^{j-1}$，换成 $dx=dm/m$ 测试给 $f_\varphi$。在 $z=-q^2$ 实负段积分跳跃时，全光线给 $b\,U_Z(v)$，法向动量换成 $z$ 给另一因子 $2b$，上面已除以 $b^2$。所以除共同常数外，内腿按 $dn'$ 读出 $n'{}^j n'{}^D$。这是[单侧色散 (6)](../orbit/cut.md)的两腿换元，$n'$ 与 $m$ 各自独立。应力在中间的次序此时带负号，后续 Cauchy 积分及约定只改 $c_0$。

在这个固定 $v$ 上，仍是原先同一份分裂。沿 $z$ 的解析路径，$k^0=(m^2-v^2+z)/(2m)$ 在 $p$ 静止标架，故由 [08 因果限制](../../20261211-ising-c4-08-even-spectrum/ward/causal.md) 的去角幂及上、下半面估计，适用单侧色散稿 (7)。先不乘 $e^{-yD}T_0^{-1}a$，扣除足够次减项的质量积分后只余 $z$ 的有限 Laurent 多项式。允许零虚度处有限阶点支撑。次数上限与 $x,y$ 测试紧段及 $v>0$ 无关，理由是原分裂和 (4) 只有固定温和阶，管深代价在各正紧带只改变常数。乘回 $z^{-D/2}T_0^{-1}a$ 并令 $z=e^{2y}$，取 $P$ 消去全部 $e^{(2lI-D)y}$ 的分量和 Cauchy 减项，正如该稿 (7) 到 (8)。得到 (2)。若中心集合改变，可另取 $P$。

$W_y$ 及固定阶 $y$ 导数的二次范数至多 $C e^{C|y|}$，由 $n'=e^y r$ 换元或减项后的有理式即得。$f_\varphi$ 在任意复平移的 Gaussian 及其导数上均二次可积。故对 (2) 可再施 $P(\partial_x)$，取 Gaussian 卷积与固定复移位，所得标量关于 $v$ 有界，且连续到 $v=0$。在 $0<v<R$ 作平均再令 $R\to\infty$ 得零，因为共同位置谱上平均趋零，所测奇标量波在零位置没有质量。这里用[零位置稿](circuit.md#位置零点)的闭型证明即可。

在[应力通道 (2)](stress.md)两边施 $P(\partial_x)P(\partial_y)$。左边按 (2) 有界且平均趋零，右边是 $-v^2$ 的多项式，故恒零。取 $v\downarrow0$。此时 $U_Z(0)$ 是 $Z$ 的压缩，写为可测实对称矩阵 $Z(m)$。由 (2)，消去共同 $c_0$ 得
$$
 \begin{split}
  &P(\partial_x)P(\partial_y)
      [D_y^\circ\mathcal G H_Z(x,y)-D_x^\circ\mathcal G H_Z(y,x)]=0,\\
  &H_Z(x,y)=
       \frac{e^{(2j-1)x}\,
                   a^\top Z(e^x)e^{(x-y)D}T_0^{-1}a}
                      {e^{2x}+e^{2y}} .
 \end{split}                                                        \tag{3}
$$
转置不用 Hermitian 共轭。注意已得到卷积后恒等式，尚未在两条有交点的真实割线上取联合限制。

## 一份主值

对固定实 $x$，$H_Z(x,y)$ 在 $|\Im y|<\pi/2$ 全纯，具有两侧分布边值。$Z(e^x)$ 只需可测有界。记上边减下边为 $J_Z(x,y)$，令 $s=x-y$。按
$(u\pm i0)^{-1}=\operatorname{pv}(1/u)\mp i\pi\delta(u)$，
$$
 \begin{split}
  J_Z(x,y)
    &=e^{(2j-3)x}\,
         a^\top Z(e^x)e^{sD}(K^{-1}-I)a\
                          \operatorname{pv}\frac1{1-e^{-2s}}\\
    &\quad-\frac{i\pi}2 e^{(2j-3)x}
          a^\top Z(e^x)(K^{-1}+I)a\,\delta(s).
 \end{split}                                                        \tag{4}
$$
上边 $y+i(\pi/2-\epsilon)$ 给 $e^{2x}-e^{2y}+i0$ 和 $e^{sD}K^{-1}$，下边给 $e^{2x}-e^{2y}-i0$ 和 $e^{sD}$。各项先用 $(x,s)$ 坐标作张量积分。公式中的主值按光滑坐标拉回，等于 $\tfrac12\operatorname{pv}(1/s)$ 加原点附近的光滑函数。对 $Z$ 无需求导。以单变量移线恢复 $D_y^\circ\mathcal G H_Z=\mathcal G J_Z$，和[对数条带 (3)](../orbit/stripe.md)相同。由 Gaussian 单射，
$$
             P(\partial_x)P(\partial_y)
                     [J_Z(x,y)-J_Z(y,x)]=0 .                       \tag{5}
$$
两项的 Dirac 部分严格相等。主值部分在互换时奇首项恰好相加。

具体令 $l=\deg P$，首项常数为 $p_l\ne0$，
$$
       A(x)=e^{(2j-3)x}a^\top Z(e^x)(K^{-1}-I)a .
$$
用 $\varphi(x)\psi((x-y)/\epsilon)$ 测试 (5)，乘 $\epsilon^{2l}$，$\varphi$ 任意光滑紧支，$\psi$ 光滑紧支于 $(1,2)$。第一项用 $(x,s)$ 坐标，第二项直接互换积分变量再用同一坐标。主部的 $2l$ 次导数全部落在 $\psi$ 时，前因子为 $(-1)^lp_l^2$，第二项把 $\psi^{(2l)}(s/\epsilon)$ 换为 $\psi^{(2l)}(-s/\epsilon)$，$\varphi$ 的位置只差 $O(\epsilon)$。其它求导项消失，因为 $|s|\asymp\epsilon$，积分长度恰抵消 $|s|^{-1}$。故
$$
      0=(-1)^l p_l^2
              \int \varphi(x) A(x)\,dx
                    \int_1^2 \frac{\psi^{(2l)}(r)}r\,dr .
$$
可取非零非负 $\psi$ 令第二因子非零，故 $A=0$。上述检验没有对中心矩阵作点态连续假设，也不需要各中心有同一 $l$。

最后在任一正紧质量窗上令 $Z$ 递增到一，得 $a^\top(K^{-1}-I)a=0$。由 $KCa=a$，左端为 $\|a\|^2-a^\top a$，取实部就是 $\|a-Ca\|^2/2$。这证明 (1)。
