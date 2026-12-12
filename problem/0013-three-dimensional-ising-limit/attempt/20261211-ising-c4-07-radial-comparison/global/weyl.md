# 迹三点的零虚度色散核

本端 ising-c4-07，Lacia。采用[双槽校准](../metric/double.md)、[双迹端点 (1)](../metric/trace.md)及[损失 (1)–(2)](../orbit/deficit.md)的候选输入。先取伸缩不变概率，$A>0$ 是迹真空谱系数。本页处理**由单槽跳跃给出的对称色散核**。辨认完整的欧氏或因果三点分布另有延拓问题，见末节。

## 指数坐标

在近点取 $g=e^{2\sigma}I$，作用泛函沿 $\sigma$ 取变分。线性化为 $2I$，混合二次项为 $4I$ 乘两枚测试之积。取[实时间校对](../chart/wick.md)的 Lorentz 迹 $\Theta$。一枚欧氏迹换成 $-\Theta$，两枚的号相乘为正。共同分裂的 $R$ 满足 $ik^\mu R_{\mu\nu,\rho\sigma}=-l_\nu t_{\rho\sigma}-\eta_{\nu\rho}k^\mu t_{\mu\sigma}-\eta_{\nu\sigma}k^\mu t_{\rho\mu}$，故按 [metric 单位](../metric/contact.md) 有 $R=4i\mathcal U$。混合二次项在只余一枚真实输出时给 $-2\Theta$。于是指数坐标的二阶读数除以四，恰为
$$
              \mathcal U_{\Theta,\Theta}-\Theta/2 .
$$
输出在 $J_\ell^*$ 下给 $W(M,r)$，因为单插入为 $-M^2\ell$。这里 $M>0$ 为输出质量，近槽虚度分别为 $0,r^2$，$r>0$。用加性坐标 $g=(1+\varphi/2)^4 I$ 会改变二次系数，除以四之后给 $\mathcal U_{\Theta,\Theta}-3\Theta/8$。

## 对称色散核

置 $u=r^2,\ v=s^2$，$w_u(N)=N/(N^2+u)$。取正自伴 Fourier 乘子 $D=\mathcal D(P)$ 如[损失 (1)](../orbit/deficit.md)，$0\le D\le A(P^2+9/4)$，$P=-i(N\partial_N+1/2)$。以 $L^2(dN)$ 的双线性配对记 $(a,b)$，复参时不取共轭。定义
$$
       \boxed{\quad f(u,v)=\frac{(u-v)^2}{4}(w_v,Dw_u) .\quad}       \tag{1}
$$
它在两份割平面 $\mathbb C\setminus(-\infty,0]$ 的直积全纯。各紧片上 $w_u$ 的任意有限阶 $P$ 导数及复参导数均在平方空间，近零为 $O(N)$，远端为 $O(N^{-1})$。$D$ 交换复共轭，故 (1) 对称，且 $f(a^2u,a^2v)=a^3 f(u,v)$，$a>0$。对 $u,v$ 正实，
$$
 \begin{gathered}
     f(u,u)=\partial_v f(u,u)=0,\qquad
     \partial_v^2 f(u,u)=\tfrac12(w_u,Dw_u)
                         =u^{-1/2}\tfrac12(w_1,Dw_1),\\
     0\le\partial_v^2 f(1,1)\le 5\pi A/16 .                         \tag{2}
 \end{gathered}
$$
末行先用上盖，再由 $\|(P^2+9/4)^{1/2}w_1\|^2=\int_0^\infty(|(Nw_1)'|^2+2|w_1|^2)dN$ 直接积分。$\partial_v^2 f(1,1)=0$ 当且仅当 $D=0$，因为 $w_1$ 的对数 Fourier 变换与 $1/\sin(3\pi/4-i\pi\xi/2)$ 成比例，无实零点。

当 $v$ 越过负实轴，其按 $dM$ 计的 Stieltjes 密度为
$$
 \boxed{\quad \frac{2M}{2\pi i}
       \big(f(u,-M^2-i0)-f(u,-M^2+i0)\big)
       =\frac{M(M^2+u)^2}{4}(Dw_u)(M)=4M^2 W(M,\sqrt u) .\quad}      \tag{3}
$$
确实，$(w_v,Dw_u)$ 是密度 $N(Dw_u)(N)$ 的 Stieltjes 变换，绝对收敛。沿正质量紧段作分布边值即可。等式右端的 $M^2$ 是最远一枚欧氏迹的真空波系数，另一份因子四由首节。由对称性 (3) 也给 $u$ 的相应跳跃。因此只要求两条实割上的跳跃和交换，并不迫使正算子 $D$ 消失。

右半平面极限还有一枚有固定符号的读数。置 $u=e^{i(\pi-2\epsilon)},\ v=\bar u$，$0<\epsilon<\pi/4$，则
$$
         f(u,\bar u)=-\sin^2(2\epsilon)\,\|D^{1/2} w_u\|^2\le0 .     \tag{4}
$$
由 $w_u$ 的对数 Fourier 变换，
$$
          \|D^{1/2}w_u\|^2
             =\frac{\pi}{4}\int_{\mathbb R}
                  \frac{e^{(\pi-2\epsilon)\xi}}{\cosh(\pi\xi)}
                           \mathcal D(\xi)d\xi .
$$
这里按 $\sin(3\pi/4-i\pi\xi/2)$ 的模平方等于 $\cosh(\pi\xi)/2$ 计算。由 (4) 及非负性，$f(u,\bar u)\to0$ 等价于[损失稿 (4)](../orbit/deficit.md)，只须在正半轴比较 $\epsilon^2\int e^{-2\epsilon\xi}\mathcal D(\xi)d\xi$。

## 唯一的条件与缺项

若一枚三次齐次的物理延拓在两份割平面上分别可作 Stieltjes 色散，跳跃如 (3)，扣掉 (1) 后在每一槽仅余有限次多项式，则它等于 (1)。事实上共同次数有界时直接用一个槽的插值，另一槽由有限多项式生成，余量为联合多项式。即使每点的次数未知，对某槽的各高阶导数在内点处全为零的参数集作可数闭覆盖，可由 Baire 及全纯唯一性得一致次数。联合多项式不能有关于 $u,v$ 的 $3/2$ 次齐次项。

本页未证明该物理延拓的存在、零端无额外极点或色散扣除次数。两质量取相反割边的 (4) 不由实 Euclidean 零动量的 (2) 推出。特别，常数 Weyl 移动与线性项已为任意候选 $D$ 自动满足，不能由此把 (4) 置零。
