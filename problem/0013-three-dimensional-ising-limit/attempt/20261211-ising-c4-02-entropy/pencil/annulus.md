# 整枚抛物线的五分之六阶法向壳

ising-02，Lacia。固定[磁质量图](magnetic.md)的三维临界 Ising 模型和有限中心窗。新增候选输入是 08 [横频移位壳 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)及[调制 (2)–(4)](../../20261211-ising-c4-08-even-spectrum/pencil/modulation.md)。沿用本端[单壳 (3)–(8)](../audit/quarter.md)、[两份代表 (5)–(13)](../audit/disjoint.md)、[估计 (3)](../review/domain.md#对截断抛物线使用二重对易子)及上游。本页的证明配合宽纵向阶跃使用 08 的平移方法，在单壳上消去横半径的损失。新上盖仍为条件推导。

## 结论

写 $2du\,dv-dy^2$，$a,b$ 为正光向动量，$H_f=b\int f(Y+x)\mu(dx)$，$Q_*=H_{y^2}=b(Y^2+\kappa)$，$Q_*\le Q$。取 $x$ 为 08 移位壳稿所用的一枚紧局域有界右楔 Poincaré 光滑 Hermitian 测试的真空向量经固定宽度原点推进 Gaussian 磨光。反楔和有限线性组合亦同。取固定 $g\in C_c^\infty(\mathbb R^\times)$，$g_R(y)=R^2g(y/R)$，则对 $A\ge2$ 有
$$
 \boxed{\begin{aligned}
   \sup_{1\le R\le A^{32}}
       \|\mathbf1_{\{A\le a\le2A\}} H_{g_R} x\|&\le C_{x,g} A^{-5/6},\\
       \|\mathbf1_{\{A\le a\le2A\}} Q_* x\|
                  &\le C_x A^{-5/6}.
 \end{aligned}}                                                     \tag{1}
$$
第一行的 $32$ 可换成任意固定正数，常数相应改变。这里横窗在缩回单位尺度后光滑且固定，不声称对所有二阶导数范数受控的变窗有第一行的上盖。

因此在[单磁图 (1)–(2)](magnetic.md)可作以下替换，仍逐枚实际切线 $X$、$z$ 正紧段、任意固定 $l\ge0$ 统一成立。取 $\gamma$ 同该稿，$D=\sqrt{1+M^2}$，$0\le b_0\le2$，
$$
 \boxed{\qquad
      \left\|D^{1+d}\kappa J_X\partial_z^l R_z\right\|\le C_d
                             \quad(0<d<2/3),\qquad
      \left\|D(|S|/D^{b_0})^s\kappa J_X\partial_z^l R_z\right\|
           \le C_s\quad
       \left(0\le s<\frac{\gamma}{1+\tfrac32(2-b_0)\gamma}\right).
           \qquad}                                                  \tag{2}
$$
$S$ 只在正质量上取值。尚未取得 $|MS|^{1/2}$ 的图界。

## 不截断纵向远端的法向壳

用 $\delta=A^{-1}$，固定 $0<\epsilon<1/20$，$l_R=c\delta^{2\epsilon}R^2$。取实 Gevrey 法窗 $\rho$，支在零附近，$\lambda=\rho''$，使 $\widehat\lambda$ 在 $[1,2]$ 离零，$\rho_\delta(u)=\delta^{-1}\rho(u/\delta)$。取 $\chi\in C_c^\infty((0,\infty))$ 在 $[1,2]$ 为一。令 $\theta$ 是在 $v\le1$ 为零、$v\ge2$ 为一的实 Gevrey 阶跃，$\theta_R(v)=\theta(v/l_R)$。两份 Gevrey 阶均固定于 $(1,2)$ 内。记
$$
 \begin{gathered}
     V_\delta(f)=\delta^{-3/4}\chi(\delta a)
                              \widehat\lambda(\delta a) H_f x,\qquad
     j_{\delta,R}(h)=\delta^{5/4}
                  \int\rho_\delta(u)\theta_R(v) h(y)
                                   T_{yy}(u,v,y)\Omega\,du\,dv\,dy,\\
     W_{\delta,R}(h)=\chi(\delta a) j_{\delta,R}(h),\qquad
     R_x=D'-A_0^\infty .
 \end{gathered}
$$
$A_0^\infty,D'$ 是原点推进下的原楔与对楔有界代表，$A_0^\infty\Omega=D'\Omega=x$。考虑支在 $c_1 R\le|y|\le c_2 R$ 的窗 $f$，有
$$
      |f|\le C R^2,\qquad \|f''\|_2\le C\sqrt R ,
$$
并且每个固定阶导数上盖是 $\delta^{-1}$ 的固定幂，$1\le R\le\delta^{-32}$。则
$$
           V_\delta(f)=R_x W_{\delta,R}(f'')+O_x(\delta^{1/4}).
                                                                    \tag{3}
$$

先核验真空积分。用 $a,k,M$ 表示外部和质量，$b=(M^2+k^2)/(2a)$，内积测度按 $da\,dk\,dM/a$ 上盖。相反适配标架按 08 移位壳稿 (3) 的证明取，$Z=N/a=i\partial_k$，$N$ 是保持 $v$ 的反向零旋转。在 $b>0$ 写
$$
        m_R(b)=b\,\widehat{\theta_R}(b),\qquad
           |m_R(b)|+|b m_R'(b)|\le C_n(1+l_R b)^{-n}.
$$
这里右侧来自紧支导数的变换，固定 $n$ 时一致。$T_{yy}$ 真空波只有标量和两个剪切标签，分别有固定系数 $U,V,W$ 使 $j_{\delta,R}$ 的振幅为固定常数乘
$$
      \delta^{1/4}(\delta a)\widehat\rho(\delta a)
                       \widehat h(k) \, Q_R(a,M,k),\qquad
      Q_R=m_R(b)\frac{M^2 U+Mk V+k^2 W}{M^2+k^2}.
                                                                    \tag{4}
$$
有限中心窗仅需各标签的 $C\,dM$ 上盖。由 $b\ge M^2/(2a)$ 先积 $M$，再积 $da/a$，得到
$$
 \|j_{\delta,R}(h)\|+\|W_{\delta,R}(h)\|
                  \le C l_R^{-1/4}\|h\|_2 .
                                                                    \tag{5}
$$
对固定 $R,\delta$ 取有限纵窗再送远端到无穷，所余由同一公式把 $l_R$ 换为远端半径，故按范数趋零。在 $b=0$ 没有应力真空原子。对所用 $h=f''$，(5) 仅为 $O(\delta^{-\epsilon/2})$。

接下来用单壳稿的扩楔代表和推进截断 $|s|\le\epsilon\log(1/\delta)$。在该稿 (5) 之前的正端式中使用 $\lambda_\delta$ 磨光 $H_f(u)$，把纵向阶跃放在 $v\asymp l_R$。该段与紧原楔截断类空，因横距与 $R$ 同阶时 $2|\Delta u|v\lesssim\delta^\epsilon R^2$，在有界 $R$ 时则取 $\delta$ 充分小使 $v$ 低于原测试的下界。与对楔测试的分离同单壳稿。按双代表 (5) 及其 Tomita 恢复，结果为扩楔代表差作用于 $\lambda_\delta\theta_R f T_{vv}$ 的真空波，误差任意幂小。这里 $\int\lambda=0$ 不影响该证明，第一份正端式对法窗线性。所用推进在纵窗只多 $4\delta/l_R$ 的有界平移，Gevrey 常数对 $R$ 一致，高阶横导数只在固定有限阶的普通能量窗中出现。

由守恒
$$
   \partial_u^2 T_{vv}=\partial_y^2 T_{yy}
                       -\partial_v\partial_y T_{yu}
                       -\partial_v\partial_u T_{uv}
$$
作两次分部。乘 $\delta^{-3/4}$ 后主项恰为 $j_{\delta,R}(f'')$。两项含 $\theta_R'$ 的窗均紧含扩楔，且与紧原楔截断类空。由单壳稿 (6) 第二项的交换证明，在扩楔代表差下为任意幂小。可先在 $b>0$ 的真空振幅上作这一步，再由 (5) 和两枚边界窗的范数存在转回整体，无须为 $v\sim\delta^{-1}$ 留下第三份边界。换回原点代表的算子误差为 $O_x(\delta)$，用 (5) 足够。$\chi(\delta a)$ 与代表差的交换同样用 $O_x(\delta)$ 及 (5)。最后 $\|H_f z\|\le C\|Q z\|$，故在单壳稿 (3)、(8) 中将 $e^{-iua}x_{0,\delta}$ 换成 $x$，只需 $O_x(\delta)$，乘 $\delta^{-3/4}$ 得 (3)。这里 $x_{0,\delta}$ 为扩楔推进的紧截断，控制 $Q$ 误差的式子不随 $f,R$ 变化。

## 移频取为壳半径的倒数倍

令 $h$ 支在上述横壳内，$\|h\|_2\le C\sqrt R$。取 $P\ge1$，$p=P/R$，允许 $p<1$。由 (4) 有 $|Q_R|\le C$ 及 $|\partial_k Q_R|\le C/M$，因为 $\partial_k b/b=2k/(M^2+k^2)$。因此
$$
     \|W_{\delta,R}(e^{ipy}h)-e^{ipZ}W_{\delta,R}(h)\|
              \le C\delta^{1/4}\sqrt p\,\|h\|_2
              \le C\delta^{1/4}\sqrt P .
$$
这里按 $dM$ 积 $\min(1,p/M)^2$，纵向 $da/a$ 留在固定倍率段。为交换 $R_x$，从 $W_{\delta,R}(h)$ 去掉 $M<1/R$，代价 $C\delta^{1/4}$。其余记作 $w$，则
$$
            \|w\|+R^{-1}\|Zw\|\le C\delta^{-\epsilon/2}.
$$
确实对 $\widehat h$ 的导数用 (5) 和 $\|yh\|_2\le C R^{3/2}$，对 $Q_R$ 的导数只须积 $\int_{1/R}^\infty M^{-2}dM=R$。取 $E=\mathbf1_{a\ge c_3/\delta}$，$2c_3$ 小于 $\chi$ 支撑下界。在高带按 08 移位壳稿的换位，
$$
  E[Z,R_x]u=E a^{-1}([N,R_x]u-[a,R_x]Zu).
$$
沿 $e^{itZ}w$ 积分，范数只付 $C_x\delta p(\|w\|+\|Zw\|)$。低带用 $[a,R_x]$ 的隔带上盖 $C_x\delta\|w\|$，因为 $e^{itZ}$ 保持 $a$。于是
$$
  \big\| R_x W_{\delta,R}(e^{ipy}h)
                   -e^{ipZ}R_x W_{\delta,R}(h)\big\|
             \le C_x\big(\delta^{1/4}\sqrt P+
                                    \delta^{1-\epsilon/2}P\big).    \tag{6}
$$

## 移频后的近似原函数

令 $h=g_R''=g''(y/R)$。取 $P=\delta^{-1/3}$，$p=P/R$。用一枚同支撑的
$$
          f_+(y)=R^2 P^{-2} e^{iP y/R}
                   \sum_{j=0}^3 P^{-j} h_j(y/R)
$$
使 $f_+''=e^{ipy}h+O_{L^2}(\sqrt R\,P^{-4})$。具体取 $h_0=-g''$，$h_j=2i h'_{j-1}+h''_{j-2}$，约定 $h_{-1}=0$，按单位变量展开两次导数即得。由 (5) 这个误差只花 $O(\delta^{-\epsilon/2}P^{-4})$。有 $|f_+|\le C y^2/P^2$、$|f_+'|\le C |y|/P$ 以及 $\|f_+''\|_2\le C\sqrt R$。由 $a$ 的二重交换子，对实虚部分别有
$$
    \|\sqrt a\,H_{f_+}x\|^2
            \le C P^{-4}\|ax\|\|Q^2x\|+
                    C P^{-2}\langle x,Qx\rangle .
$$
因 $Q_*$ 和 $Q$ 在共同谱比较，第一项可直接用 $|H_{f_+}|^2\le C Q^2/P^4$，第二项用 $H_{|f_+'|^2}\le C Q/P^2$。因此
$$
                         \|V_\delta(f_+)\|\le C_x\delta^{-1/4}/P .
$$
合并两份 (3)、(6) 和这份上盖，得到 $\|V_\delta(g_R)\|\le C_{x,g}\delta^{1/12}$。由 $\widehat\lambda$ 在法向单位壳离零即得 (1) 首行。

## 求和不损失对数

对 $y^2$ 作非负光滑二幂分割。在 $1\le R\le A^{32}$ 的壳上重取
$$
        P=\delta^{-1/3}R^{-1/256}\ge\delta^{-5/24}.
$$
前面只在最后合并时指定 $P$，故各式照旧。选择一枚固定非负光滑环窗 $g_*$，在所测壳上足够大，则 $|f_+'|^2\le C P^{-2} R^2 g_*(y/R)$。按单壳稿 (7) 的期望上盖，原来的半阶图估计加强为
$$
     \|V_\delta(f_+)\|
           \le C_x\delta^{-1/4}\big(P^{-2}+P^{-1}R^{-1/16}\big)
           \le C_x\big(\delta^{1/6}+
                             \delta^{1/12} R^{-15/256}\big).
$$
(6) 的第一项为 $C_x\delta^{1/12}R^{-1/512}$。其余费用 $\delta^{1-\epsilon/2}P,\delta^{1/4},\delta^{-\epsilon/2}P^{-4}$ 均为 $O(\delta^{1/6})$。故在这些二幂壳上求和仍为 $O(\delta^{1/12})$。中心固定紧窗用 08 移位壳 (1)，对 $R>A^{32}$ 用单壳稿 (7) 的 $C_x R^{-1/32}$ 求和，得 (1) 次行。因此 $Q_*x$ 属于 $(1+a)^r$ 的域，$r<5/6$。

## 带到单磁波

(1) 的常数对[单磁图稿 (3)](magnetic.md#紧楔的多项式上盖)所用的测试族，仍只付定位参数 $R_0$ 的固定幂及固定阶 Poincaré 导数。理由如下。小步只需 $\delta\le R_0^{-m}$，取 $m$ 固定充分大，$R\le C R_0$ 的壳上用 $l_R$ 低于原测试的 $v$ 余量，更大壳用横距。$Q^2$ 和 $Q$ 的界、扩楔代表和任意固定阶群导数同该稿。新增的换位只用固定阶 $a,N$ 交换子。余下 $A\le R_0^m$ 的壳用 $Q$ 的普通上盖。固定中心横窗也可用上面同一推导，把 $l_R$ 换成 $c\delta^{2\epsilon}$，用 $b$ 的图代替 $y^2$ 的支配。这样无需在新一族测试上假定 08 的常数一致。

故在单磁图稿的紧楔移域及有限阶平坦构造中可取 $1/2<r<r_1<5/6$，谱插值、补偿参数的二幂和以及中心换元不变。得到 (2)。本页不用 08 的逐条件概率奇异性，仍保留单磁角尾的真实张量输入。

## 版本

所读 Git blob 短号为 08 移位壳 b18ef61c1084、横频消项 fdffd52feb39、本端双代表 52af5bbc7bcb、单壳 171d7abe0f28。其余依赖和版本同[单磁图稿](magnetic.md)。
