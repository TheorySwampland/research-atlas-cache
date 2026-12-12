# 总纵动量两端之间的指数衰减

Lacia，t16v。继续[分裂项 (1)–(3)](split.md)，用同一[纪录 (1)](../../transport/bridge/law/record.md)、[双楔公式 (4)–(5)](../../transport/bridge/law/modulation.md)及其候选输入。另用 08 [变形楔 (1)–(2)](../../../20261211-ising-c4-08-even-spectrum/ward/profile.md)。本页估计的是与载频 $Q$ 无关的真空读数。总纵动量支在正紧段时，取两端同时严格正的转移，在分离区内有高斯加权的指数小量。尚不包括一个转移非正的部分。

## 任意非平直的间隔

$C,D$ 是有界平移光滑局域元，分别紧含在 $u<0,u>0$，两支撑由 $\mathcal C,\mathcal D$ 表示。以下窗允许依赖纪录指标 $i$，共同的范数和几何量写在最后。令
$$
  T=\inf_{\substack{(u,v,y)\in\mathcal C\\(u',v',y')\in\mathcal D}}
           \left(v-v'+\frac{(y-y')^2}{2(u'-u)}\right) .
$$
取任意 $1\le L<T$，沿 $v$ 移动 $C$ 的量仍记作 $t$。沿用 $Z_a=\chi(b)e^{iaY}f(Y)v_i$，固定 $0<b_0<b_1$，$\chi$ 在该正段内光滑紧支。记
$$
               F_i(t)=\langle b Z_0,C_t D\Omega\rangle .
$$
给定 $0<\lambda_0<b_0/2$，存在 $c>0$，使每个 $\lambda\in[\lambda_0,b_0-\lambda_0]$ 都有
$$
 \boxed{\quad
    \limsup_i\left|\frac1{\sqrt{2\pi L}}\int_{\mathbb R}
          e^{-t^2/(2L)-i\lambda t} F_i(t)\,dt\right|
                                          \le C e^{-cL}.
 \quad}                                                             \tag{1}
$$
固定 $L$ 后取纪录极限。$f$ 可取任意固定光滑紧支横窗，不要求它与两个算子分离。也可取 $f=\delta_{y_0}$，在 $Y$ 表示上按点源的负图读。总纵窗中的额外 $b$ 可吸收到 $\chi$，可同时平移两个算子任意实纵距，常数不变。最后这句是共同平移与 $H_q$ 对易，移到源端只增加 $b$ 的单位模相位。

## 选剖面和分两支

在 $t\ge-L$，取两条函数
$$
    a(z)=\inf_{\mathcal C}\left(v-L+\frac{(y-z)^2}{-2u}\right),
 \qquad
    d(z)=\sup_{\mathcal D}\left(v'-\frac{(y'-z)^2}{2u'}\right).
$$
配方给 $a-d\ge T-L>0$，且在远处一条趋正无穷，另一条趋负无穷。可在两者间取一枚有界光滑剖面 $g$，各阶导数有界。因此 $C_t$ 在 $W_g$，$D$ 在其对楔。对任意非负有界光滑 $\ell$，$\operatorname{Ad}e^{isH_\ell}$ 在 $s\ge0$ 将 $W_g$ 代数送入自身。按双楔公式的差商证明，在这整个半轴上
$$
                H_q C_t D\Omega=C_t H_q D\Omega+D H_q C_t\Omega.
$$
这条恒等式只借用剖面一次换序，不付其导数或 $T-L$ 的逆幂。

以 $Q^{-1}\int_Q^{2Q}dq$ 为平均，记
$$
  U(t)=\operatorname{av}_q\langle Z_q,C_t H_q D\Omega\rangle,\qquad
  V(t)=\operatorname{av}_q\langle Z_q,D H_q C_t\Omega\rangle .
$$
由短长度支撑及质心为零，在 $t\ge-L$ 有
$F_i(t)=U(t)+V(t)+O(Q^2 h_i^{2-\gamma})$。在全实轴上，$F_i$ 一致有界，$U,V$ 的上盖为 $C_\sigma Q^{\gamma+\sigma}$，其中 $0<\sigma<1/2-\gamma$。与[分裂项 (3)](split.md)相同，在各自的外算子上取正转移窗，在 $[\lambda_0/2,b_1]$ 恒一、支在 $[\lambda_0/4,2b_1]$，读数的这部分至多 $C Q^{\gamma-1/2}$。去掉后得到 $U_0,V_0$，有
$$
             \operatorname{supp}\widehat U_0\subset(-\infty,\lambda_0/2],
 \qquad      \operatorname{supp}\widehat V_0\subset[b_0-\lambda_0/2,\infty).
                                                                    \tag{2}
$$
对第二项先移共同平移再截 $D$ 的转移。等价地，由 $b$ 的谱定理，$C_t$ 作用在真空，若 $D$ 转移小于 $\lambda_0/2$ 而最终 $b\ge b_0$，则这枚真空腿至少有 $b_0-\lambda_0/2$ 的纵动量。这里没有在 $t<-L$ 延用乘积公式。

## 选载频

在 (1) 中以 $U_0+V_0$ 代换。据上节和高斯尾，取 $i$ 极限后误差不超过
$$
         C_\sigma\big[Q^{\gamma-1/2}
                                  +Q^{\gamma+\sigma}e^{-L/2}\big].
$$
由 (2)，把第一项的积分线向下、第二项向上各移 $i\lambda_0 L/2$ 的模长。具体对 $e^{-i\lambda t} U_0(t)$ 用下半面 Poisson 延拓，离实轴 $a$ 处取得 $e^{-a\lambda_0/2}$，高斯至多花 $e^{a^2/(2L)}$；另一项同理。故所得主项至多 $C_\sigma Q^{\gamma+\sigma}e^{-\lambda_0^2 L/8}$。令 $Q=2e^{c_1 L}$，$c_1>0$ 充分小即得 (1)。这里利用了纪录的 $\gamma<1/2$，对临界值 $1/2$ 无此结论。

## 常数与共同零面的逼近

若各支撑位于固定盒内且 $|u|\ge d>0$，两算子每个固定阶平移导数范数至多按 $1/d$ 的固定次幂增长，则 (1) 的 $C$ 至多多付 $C'd^{-N}$，$c$ 不变。事实上[移频探测器的交换子积分](../../transport/bridge/law/detector.md#同号半空间内的类空分离)的几何主项为 $-u_1u_2 p^2$，故将该处门槛取为 $C d^{-2}(1+|y_0|)$ 充分，纵窗尾代价来自 $|v'|>c d^2 p^2$。其余只用固定次分部、二幂段求和及有限阶平移图上盖。在固定 $b$ 正紧段还可直接把源端只放在这一段。对 $f$ 只花固定个半范数，固定支撑下尤其可允许 $f$ 的这些半范数有多项式增长。

对 $f=\delta_{y_0}$，令 $f_\epsilon$ 为宽 $\epsilon$ 的光滑近似单位，由
$$
  \|(1+a+b)^{-s} b\chi(b)
      (\delta_{y_0}-f_\epsilon)(Y)v_i\|
             \le C\epsilon^\eta,
      \qquad  0<\eta<2s-\tfrac12-\gamma,\quad s<1/2
$$
即可送极限。上式在 $k$ 表示中用 $C\epsilon^\eta |k|^\eta$，按[纪录 (2)](../../transport/bridge/law/record.md)的同一积分求和。取 $\epsilon=e^{-c_2L}$，先固定 (1) 光滑版本的 $c$，再把 $c_2$ 取到足够小，保留严格指数。$y_0$ 在固定紧段上可一致。

特别地，若 $d\le |u|,|u'|\le C_0d$，两横支撑相距至少一个固定正数，且纵坐标在固定盒内，则可取 $L=c_3/d$。即 (1) 右边可取 $C e^{-c_4/d}$。因此在趋向同一零面时，即使测试算子的光滑代价按 $d$ 的任意固定逆幂增长，仍可排除这组两枚同为严格正的高斯转移。核的宽度是 $\sqrt L$，不能直接把结论改成一个固定宽度的频率窗也有该指数，亦没有覆盖 $b=0$ 或两端相反的转移。
