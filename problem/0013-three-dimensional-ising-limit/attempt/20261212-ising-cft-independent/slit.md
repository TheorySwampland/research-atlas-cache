# 一维因果上盖的严格改进

用[割域估计 (4)](retarded.md)及[中央段 (2)](central-tube.md)。记
$$
        \nu=d\sin\zeta,\quad
           \zeta=u+iv,\quad |u|<\pi/2,\qquad
             \rho_d(\nu)=\sqrt{d^2-\nu^2}=d\cos\zeta .
$$
这是整个 $\mathcal O_d$ 的条带参数，根在零点为正。$d=2\mu-(\omega(p')+\omega(p))/2$。对小实靶动量片一致，有
$$
  \boxed{\begin{split}
      |\langle B(\nu,\cdot), h_n\rangle|
           &\le C\|h\|_{C^M}
                    (1+|n|+|\nu|+\delta(\nu)^{-1})^M\\
           &\qquad\cdot\exp\{-N_n(\operatorname{Re}\rho_d(\nu)
                                       +c\cos u\,e^{-2|v|})\},
    \end{split}}
 \tag{1}
$$
其中 $N_n=(|n|-1)_+$，$\delta(\nu)$ 为距实切口的距离。对任意固定阶靶动量导数允许改变常数。这个严格改进来自**两条内腿在中央实段已经截肢**。只有因果性的一般粗上盖不足以直接代入复质量壳。

## 去掉恰好一份根指数

对大 $N=N_n$，置 $s_N=\pi/2-1/N$，先取 $|u|\le s_N$。在此有 $\delta(\nu)\ge c N^{-2}$。确实投影落在两实端点之间时，用
$|\sin\zeta\mp1|=\cosh v\mp\sin u$。投影越过一端点时，$|\sinh v|\ge|\cot u|$，故 $|\operatorname{Im}\nu|\ge d\cos^2 u$。取 $\|h\|_{C^M}\le1$。在条带上令
$$
             f_N(\zeta)=
              \frac{e^{N d\cos\zeta}\langle B(d\sin\zeta,\cdot),h_n\rangle}
                                      {(2\cos(\zeta/2))^J},
$$
$J$ 取足够大的固定数。由[粗上盖](retarded.md#支撑给出的粗管)，指数中尚可能增长的部分正好为
$$
                     N d\cos u\,e^{-|v|}.
$$
在两竖边上一致有界，且在 $|v|\to\infty$ 对固定 $N$ 趋零。分母模至少 $c e^{J|v|/2}$ 乘固定常数，可支付原来的 $|\nu|$ 幂。因此先在有限矩形再送高，最大模给
$$
                    \sup_{|u|\le s_N}|f_N(\zeta)|\le C N^{M_1}.
 \tag{2}
$$
此处指数的等式使用因果支撑 $|t|\ge|x|$ 的准确信息。只用空间中心与时间的固定倍比较会损失整个论证。

## 将一段严格余量送到整个条带

在 $v=0, |u|\le u_0$ 的固定小段，由[中央空间余量](central-tube.md)与 $d\le\mu$，
$|f_N|\le C e^{-c_1 N}$。用 (2) 归一使函数模至多一，调整 $c_1$ 仍有指数小量。考虑上半条带，取底边这段的调和测度。对 $v\ge1$，下界为
$$
             c \cos\!\left(\frac{\pi u}{2s_N}\right)
                                        e^{-2v} .
$$
为证用映射
$\exp(i\pi(\zeta+s_N)/(2s_N))$
到上半单位盘，底段为弧，弧长有固定正下界且离两端有正距。半盘 Poisson 核为整盘核减实轴反射核。当半径 $r\le e^{-1}$，其在该弧上至少为 $c r\sin\theta$，$\theta$ 为映点的极角。因 $1\le\pi/(2s_N)\le2$ 得所述下界。下半条带一样。故由两常数定理，在 $|v|\ge1$ 得另一个指数小量，其负指数至少为上式乘 $c'N$。在 $|v|\le1$ 的中间矩形用上下边已经得到的余量。可直接将
$$
      \cos\!\left(\frac{\pi u}{2s_N}\right)
         \frac{\cosh(\pi v/(2s_N))}{\cosh(\pi/(2s_N))}
$$
乘一个 $c''N$ 作 $-\log|f_N/(C N^{M_1})|$ 的调和下障碍，取常数足够小。所以 $|u|\le \pi/2-2/N$ 时结论 (1) 成立，因这时两份余弦有固定倍的下比较。其余窄边 $N\cos u\le2$，原来的粗上盖已满足 (1)，可多乘常数。小 $N$ 同理。导数版本对先求出的靶动量导数作同一标量论证即可。

## 整个前向割面与实边缘附近的斜管

取单位空间分割，每个支撑在 $[n-1,n+1]$，将 $e^{-ikx}$ 乘入。$N_n$ 与 $|n|$ 的固定差会在大虚频时产生 $e^{O(|\operatorname{Im}k|)}$，故为得到高能多项式界，还需缩小分割宽度。明确地，改用间隔 $\ell$ 的分割，$0<\ell\le1$，支在 $[n\ell-\ell,n\ell+\ell]$。将前证的 $N_n$ 换成 $(|n|\ell-\ell)_+$ 即可逐行成立，$M$ 阶测试范数多花 $\ell^{-M}$。对 $N_n$ 有界时用粗上盖支付，两指数之差为 $O(N_n)$，同样一致。取
$$
              \ell=(1+|k|+|\nu|)^{-1}.
$$
因此 $B$ 有全纯代表于
$$
      \boxed{\quad
            |\operatorname{Im}k|<
                  \operatorname{Re}\rho_d(\nu)+
                                 \tfrac12 c \cos u\,e^{-2|v|}.
                   \quad}
 \tag{3}
$$
在此域内有
$$
                    |B|\le C(1+|\nu|+|k|+\delta(\nu)^{-1})^{M'}.
 \tag{4}
$$
确实分割的近端误差 $\ell |\operatorname{Im}k|$ 有界，而 $\cos u\,e^{-2|v|}$ 的倒数至多是 $1+|\nu|+\delta(\nu)^{-1}$ 的固定次幂。后者用 $e^{|v|}\le C(1+|\nu|)$，再将 $u$ 沿实方向送至最近的竖边，得 $\delta(\nu)\le C \cos u\,(1+|\nu|)$。总和是指数尾乘多项式。定义全纯代表时对局部紧集可以固定分割，重叠部分按实横频的唯一性粘合。缩小分割仅为估计。

当 $p'=p=0$，$d=\mu$，$k=i\rho_\mu(\nu)$ 在 (3) 内。故
$$
          \boxed{\qquad
              \mathscr M_L(\nu)=
                 \frac{2\mu}{Z_L} B(\nu,i\rho_\mu(\nu);0,0)
                         \qquad(\nu\in\mathcal O_\mu)
                      \qquad}
 \tag{5}
$$
是[欧氏振幅的同一延拓](central-tube.md#取到复横动量)，全域至多按 (4) 增长。由实中央段、交叉对调及唯一性，它为偶，关于实轴共轭对称。

再固定任一实 $E_*>\mu$。对 $E$ 在其小邻域，$\nu=E+i s$，$s>0$ 足够小，$p,p'$ 也在一小实动量片，有某个
$\sigma>E_*/\sqrt{E_*^2-\mu^2}$
使
$$
           |\operatorname{Im} k|<\sigma s
 \tag{6}
$$
仍在 (3) 中，且满足 (4)。因为
$\operatorname{Re}\rho_d(E+is)/s\to E/\sqrt{E^2-d^2}$，
$\cos u/s\to1/\sqrt{E^2-d^2}$，
而此处 $e^{-2|v|}$ 有固定正下界。先用 $p=p'=0$ 的严格余量再取小邻域。式 (6) 将使上边缘的分布能在两条外壳同时取值，即使没有任何高能的弹性完备假设。
